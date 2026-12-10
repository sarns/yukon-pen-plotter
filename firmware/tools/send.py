#!/usr/bin/env python3
"""Send G-code to the Yukon (runs on the PC, not on the Yukon).

    python3 send.py /dev/ttyACM0 drawing.gcode    draw a file
    python3 send.py /dev/ttyACM0                  type lines by hand

Every line waits for "ok" or "error: ..." from the Yukon. On an error,
sending stops. Needs pyserial (pip install pyserial).
"""

import sys
import time

import serial


def wait_for_reply(port):
    while True:
        line = port.readline().decode("utf-8", "replace").strip()
        if not line:
            continue
        if line == "ok":
            return True
        if line.startswith("error"):
            print(line)
            return False
        print(line)                       # messages starting with "# ..."


def send(port, line):
    port.write((line.strip() + "\n").encode())
    return wait_for_reply(port)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    port = serial.Serial(sys.argv[1], 115200, timeout=1)
    time.sleep(0.5)
    port.reset_input_buffer()
    if not send(port, "?"):
        return 1

    if len(sys.argv) < 3:
        try:
            while True:
                send(port, input("> "))
        except EOFError:
            return 0
        except KeyboardInterrupt:
            port.write(b"\x03")
            return 0

    with open(sys.argv[2]) as file:
        lines = [s for s in (r.split(";", 1)[0].strip() for r in file) if s]
    start = time.time()
    for number, line in enumerate(lines, 1):
        try:
            success = send(port, line)
        except KeyboardInterrupt:
            port.write(b"\x03")              # Ctrl-C ends the program on the Yukon
            print("\naborted, restart the Yukon (reset or USB)")
            return 1
        if not success:
            print("aborted at line %d: %s" % (number, line))
            send(port, "M5")
            return 1
        print("\r%d/%d" % (number, len(lines)), end="", flush=True)
    print("\ndone in %.0f s" % (time.time() - start))
    return 0


if __name__ == "__main__":
    sys.exit(main())
