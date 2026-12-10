# Motion control of the CoreXY pen plotter.
# Knows no hardware: stepper motors, servo and switches are passed in by main.py.
# So it also runs in CPython (see tools/simulation.py).

import math
import time

import config as C
from gcode import GCodeError, parse

try:
    sleep_ms = time.sleep_ms              # MicroPython
except AttributeError:
    def sleep_ms(ms):                     # CPython
        time.sleep(ms / 1000)


class PlotterError(Exception):
    pass


# G-codes that programs like Inkscape or vpype emit and that change nothing here
G_NO_EFFECT = (17, 40, 49, 54, 61, 64, 80, 94)


class Plotter:
    def __init__(self, stepper_a, stepper_b, servo, switch_x, switch_y,
                 motors_enable, motors_disable, abort=None):
        if C.SWAP_MOTORS:
            stepper_a, stepper_b = stepper_b, stepper_a
        self.a = stepper_a
        self.b = stepper_b
        self.servo = servo
        self.switch_x = switch_x          # functions: True = switch triggered
        self.switch_y = switch_y
        self._motors_enable = motors_enable
        self._motors_disable = motors_disable
        self.motors_on = False
        self.abort = abort                # function: True = stop at once (BOOT button)

        # Logical position (mm) and the position where the motors count "0"
        self.x = 0.0
        self.y = 0.0
        self.x0 = 0.0
        self.y0 = 0.0
        self.homed = False
        self.relative = False
        self.feed = C.DRAW_DEFAULT            # mm/s
        self.motion = 0                       # modal: 0 = G0, 1 = G1
        self.pen_down = None
        self.pen(False)

    # --- Hardware --------------------------------------------------------------

    def enable(self):
        if not self.motors_on:
            self._motors_enable()
            self.motors_on = True

    def disable(self):
        self.pen(False)
        if self.motors_on:
            self._motors_disable()
            self.motors_on = False
        self.homed = False                 # carriage can now be moved by hand

    def pen(self, down):
        if down == self.pen_down:
            return
        self.servo.pulse(C.PEN_DOWN_US if down else C.PEN_UP_US)
        self.pen_down = down
        sleep_ms(C.PEN_DELAY_MS)

    # --- Kinematics ------------------------------------------------------------

    def _motor_mm(self, x, y):
        dx = x - self.x0
        dy = y - self.y0
        return C.DIRECTION_A * (dx - dy), C.DIRECTION_B * (dx + dy)

    def _drive_motors(self, x, y, duration):
        """Drive both motors to the target in the same time (straight line)."""
        if self.abort is not None and self.abort():
            self.pen(False)               # motors stay energised, position stays valid
            raise PlotterError("aborted")
        target_a, target_b = self._motor_mm(x, y)
        dist_a = abs(self.a.unit_diff(target_a))
        dist_b = abs(self.b.unit_diff(target_b))
        duration = max(duration, max(dist_a, dist_b) / C.MOTOR_MAX, 0.002)
        if dist_a > 0:
            self.a.move_to(target_a, duration)
        if dist_b > 0:
            self.b.move_to(target_b, duration)
        self.a.wait_for_move()
        self.b.wait_for_move()
        self.x = x
        self.y = y

    def _line(self, x, y, v):
        """Straight move with trapezoid ramp, in pieces of constant speed."""
        dx = x - self.x
        dy = y - self.y
        length = math.sqrt(dx * dx + dy * dy)
        if length < 1e-6:
            return
        self.enable()
        vs = min(C.START_V, v)
        ramp = (v * v - vs * vs) / (2 * C.ACCELERATION)
        ramp = min(ramp, length / 2)

        bounds = [0.0]
        if ramp > 0:
            n = max(1, int(math.ceil(ramp / C.RAMP_SEGMENT_MM)))
            bounds += [ramp * (i + 1) / n for i in range(n)]
            if length - ramp > bounds[-1] + 1e-6:
                bounds += [length - ramp * (n - 1 - i) / n for i in range(n)]
        if bounds[-1] < length - 1e-6:
            bounds.append(length)
        bounds[-1] = length

        x_start = self.x
        y_start = self.y
        for i in range(1, len(bounds)):
            s0 = bounds[i - 1]
            s1 = bounds[i]
            middle = (s0 + s1) / 2
            speed = min(v,
                        math.sqrt(vs * vs + 2 * C.ACCELERATION * middle),
                        math.sqrt(vs * vs + 2 * C.ACCELERATION * (length - middle)))
            if i == len(bounds) - 1:
                target_x, target_y = x, y
            else:
                target_x = x_start + dx * s1 / length
                target_y = y_start + dy * s1 / length
            self._drive_motors(target_x, target_y, (s1 - s0) / speed)

    # --- Homing ----------------------------------------------------------------

    def _step(self, dx, dy, v):
        self._drive_motors(self.x + dx, self.y + dy, math.sqrt(dx * dx + dy * dy) / v)

    def _approach(self, name, dir_x, dir_y, switch):
        # If the switch is already triggered, back off first
        if switch():
            self._step(-dir_x * C.BACKOFF_MM, -dir_y * C.BACKOFF_MM,
                       C.HOMING_FAST)
            if switch():
                raise PlotterError("switch %s does not release (cable? NC contact?)" % name)

        for fast in (True, False):
            v = C.HOMING_FAST if fast else C.HOMING_SLOW
            s = C.HOMING_STEP_FAST if fast else C.HOMING_STEP_SLOW
            limit = C.HOMING_MAX_MM if fast else 2 * C.BACKOFF_MM
            dist = 0.0
            while not switch():
                if dist > limit:
                    self.disable()
                    raise PlotterError("switch %s not reached" % name)
                self._step(dir_x * s, dir_y * s, v)
                dist += s
            if fast:
                self._step(-dir_x * C.BACKOFF_MM, -dir_y * C.BACKOFF_MM,
                           C.HOMING_FAST)
                if switch():
                    raise PlotterError("switch %s does not release" % name)

    def home(self):
        self.pen(False)
        self.homed = False
        self.enable()
        # Y to the rear first, then X to the left. This way X never travels at the front
        # corner: there the pen would hit the frame bracket if it overshot the X switch.
        # Then set the positions.
        self._approach("Y", 0, 1, self.switch_y)
        self.y0 += C.Y_SWITCH - self.y
        self.y = C.Y_SWITCH
        self._step(0, -C.BACKOFF_MM, C.HOMING_FAST)

        self._approach("X", -1, 0, self.switch_x)
        self.x0 += C.X_SWITCH - self.x
        self.x = C.X_SWITCH
        self._step(C.BACKOFF_MM, 0, C.HOMING_FAST)
        self.homed = True

    # --- G-code ----------------------------------------------------------------

    def status(self):
        return "X:%.3f Y:%.3f Pen:%s Homed:%s %s" % (
            self.x, self.y, "down" if self.pen_down else "up",
            "yes" if self.homed else "no", "G91" if self.relative else "G90")

    def execute(self, line):
        """Execute one line. Returns messages, raises on errors."""
        text = line.strip()
        command = text.upper()
        if not text:
            return []
        if command == "?":
            return [self.status()]
        if command == "$H":
            self.home()
            return [self.status()]
        if command.startswith("$"):
            raise GCodeError("not supported: %s" % text)

        words = parse(text)
        g = [int(w) for b, w in words if b == "G"]
        m = [int(w) for b, w in words if b == "M"]
        values = {}
        for b, w in words:
            if b not in "GMN":
                if b in values:
                    raise GCodeError("%s twice" % b)
                values[b] = w
        for b in values:
            if b not in "XYZFPS":
                raise GCodeError("unknown word %s" % b)

        messages = []
        motion = None
        dwell = False
        go_home = False
        for code in g:
            if code in (0, 1):
                motion = code
            elif code == 4:
                dwell = True
            elif code == 20:
                raise GCodeError("G20 (inches) not supported")
            elif code == 21 or code in G_NO_EFFECT:
                pass
            elif code == 28:
                go_home = True
            elif code == 90:
                self.relative = False
            elif code == 91:
                self.relative = True
            else:
                raise GCodeError("G%d not supported" % code)

        if "F" in values:
            if values["F"] <= 0:
                raise GCodeError("F must be greater than 0")
            self.feed = values["F"] / 60.0

        for code in m:
            if code in (3, 4):
                self.pen(True)
            elif code in (2, 5, 30):
                self.pen(False)
            elif code in (18, 84):
                self.disable()
            elif code == 114:
                messages.append(self.status())
            elif code == 119:
                messages.append("Switch X:%s Y:%s" % (
                    "triggered" if self.switch_x() else "free",
                    "triggered" if self.switch_y() else "free"))
            elif code == 280:
                # Set the servo directly, for adjusting the pen positions: M280 S1500 (microseconds)
                us = values.get("S", 0)
                if not 500 <= us <= 2500:
                    raise GCodeError("M280 needs S500 to S2500 (microseconds)")
                self.servo.pulse(us)
                self.pen_down = None
            else:
                messages.append("M%d ignored" % code)

        if go_home:
            self.home()
        if dwell:
            sleep_ms(int(values.get("P", 0) * 1000))   # P in seconds as in Grbl/FluidNC

        if motion is not None:
            self.motion = motion
        if "Z" in values:
            z = values["Z"]
            if not self.relative:
                self.pen(z <= C.Z_THRESHOLD)
            elif z != 0:
                self.pen(z < 0)            # G91: Z- lowers, Z+ lifts
        if "X" in values or "Y" in values:
            self._move(values.get("X"), values.get("Y"))
        return messages

    def _move(self, x, y):
        if self.relative:
            dx = x or 0.0
            dy = y or 0.0
            if not self.homed:
                if abs(dx) > C.MAX_MOVE_UNHOMED or abs(dy) > C.MAX_MOVE_UNHOMED:
                    raise PlotterError("without homing at most %g mm" % C.MAX_MOVE_UNHOMED)
            x = self.x + dx
            y = self.y + dy
        else:
            if not self.homed:
                raise PlotterError("home first ($H or G28)")
            x = self.x if x is None else x
            y = self.y if y is None else y

        if self.homed:
            if not (C.X_MIN - 1e-6 <= x <= C.X_MAX + 1e-6 and C.Y_MIN - 1e-6 <= y <= C.Y_MAX + 1e-6):
                raise PlotterError("target X%.2f Y%.2f outside the travel range" % (x, y))

        if self.motion == 0:
            v = C.RAPID
        else:
            v = min(self.feed, C.DRAW_MAX)
        self._line(x, y, v)
