# Pen plotter with Pimoroni Yukon: startup program.
#
# Operation
#   USB serial:  send one G-code line, the answer is "ok" or "error: ...".
#                tools/send.py sends whole files line by line.
#   Button B:    homing
#   Button A:    draw config.DRAWING_FILE from the Yukon (homing required first)
#   Button BOOT: during a move: stop (pen up, motors stay on).
#                When idle: end the program, motors off.
#   Ctrl-C over USB (also in tools/send.py): end the program immediately.

import select
import sys

from machine import Pin
from pimoroni_yukon import Yukon, SLOT1, SLOT2, SLOT3, SLOT4, SLOT5, SLOT6
from pimoroni_yukon.devices.stepper import OkayStepper
from pimoroni_yukon.modules import DualMotorModule, QuadServoDirectModule, QuadServoRegModule

import config as C
from gcode import GCodeError
from plotter import Plotter, PlotterError

SLOTS = {1: SLOT1, 2: SLOT2, 3: SLOT3, 4: SLOT4, 5: SLOT5, 6: SLOT6}

yukon = Yukon()
module_a = DualMotorModule(current_limit=C.CURRENT_LIMIT_A)
module_b = DualMotorModule(current_limit=C.CURRENT_LIMIT_A)
module_servo = QuadServoRegModule()
module_switches = QuadServoDirectModule(init_servos=False)
stepper_a = None
stepper_b = None


def motors_enable():
    module_a.enable()
    module_b.enable()
    stepper_a.hold()
    stepper_b.hold()


def motors_disable():
    stepper_a.release()
    stepper_b.release()
    module_a.disable()
    module_b.disable()


def boot_abort():
    """BOOT pressed: wait until released, then True."""
    if not yukon.is_boot_pressed():
        return False
    while yukon.is_boot_pressed():
        pass
    return True


def wait_released(name):
    while yukon.is_pressed(name):
        pass


def respond(plotter, line):
    """Execute one line and print the answer. True on success."""
    try:
        for message in plotter.execute(line):
            print("# " + message)
        print("ok")
        return True
    except (GCodeError, PlotterError) as error:
        print("error: %s" % error)
        return False


def draw_file(plotter):
    if not plotter.homed:
        print("# home first (button B)")
        return
    print("# drawing %s" % C.DRAWING_FILE)
    yukon.set_led("A", True)
    number = 0
    try:
        with open(C.DRAWING_FILE) as file:
            for line in file:
                number += 1
                if boot_abort():
                    print("# aborted at line %d" % number)
                    break
                if not respond(plotter, line):
                    print("# line %d: %s" % (number, line.strip()))
                    break
    except OSError:
        print("error: %s not found" % C.DRAWING_FILE)
    plotter.pen(False)
    yukon.set_led("A", False)
    print("# done")


try:
    yukon.register_with_slot(module_a, SLOTS[C.SLOT_MOTOR_A])
    yukon.register_with_slot(module_b, SLOTS[C.SLOT_MOTOR_B])
    yukon.register_with_slot(module_servo, SLOTS[C.SLOT_SERVO])
    yukon.register_with_slot(module_switches, SLOTS[C.SLOT_SWITCHES])
    yukon.verify_and_initialise()

    stepper_a = OkayStepper(module_a.motor1, module_a.motor2,
                            steps_per_unit=C.STEPS_PER_MM,
                            current_scale=C.CURRENT_SCALE,
                            microsteps=C.MICROSTEPS)
    stepper_b = OkayStepper(module_b.motor1, module_b.motor2,
                            steps_per_unit=C.STEPS_PER_MM,
                            current_scale=C.CURRENT_SCALE,
                            microsteps=C.MICROSTEPS)

    # NC contact between signal and GND: closed = 0, triggered or broken cable = 1
    pin_x = module_switches.servo_pins[C.SWITCH_X]
    pin_y = module_switches.servo_pins[C.SWITCH_Y]
    pin_x.init(Pin.IN, Pin.PULL_UP)
    pin_y.init(Pin.IN, Pin.PULL_UP)

    yukon.enable_main_output()
    module_servo.enable()                 # 5 V regulator of the servo module
    servo = module_servo.servos[0]

    plotter = Plotter(stepper_a, stepper_b, servo,
                      lambda: pin_x.value() == 1,
                      lambda: pin_y.value() == 1,
                      motors_enable, motors_disable, boot_abort)

    inputs = select.poll()
    inputs.register(sys.stdin, select.POLLIN)
    print("# penplotter ready, %.1f V" % yukon.read_input_voltage())

    while True:
        if inputs.poll(10):
            respond(plotter, sys.stdin.readline())
        elif yukon.is_pressed("B"):
            wait_released("B")
            respond(plotter, "$H")
            yukon.set_led("B", plotter.homed)
        elif yukon.is_pressed("A"):
            wait_released("A")
            draw_file(plotter)
        elif yukon.is_boot_pressed():
            break

finally:
    if stepper_a is not None:
        stepper_a.release()
    if stepper_b is not None:
        stepper_b.release()
    yukon.reset()
