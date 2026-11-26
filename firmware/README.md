# PAROL6 firmware (Arduino Mega 2560)

PlatformIO project for the firmware that drives the six stepper motors and
reads the six limit switches of the arm.

This folder is **not** a ROS 2 package: it is deliberately outside `src/` and
carries a `COLCON_IGNORE` file, so `colcon build` never looks at it.

## Layout

```text
firmware/
├── platformio.ini     # board, framework and library list
├── src/main.cpp       # the firmware itself
├── include/           # own .h header files (empty for now)
├── lib/               # own libraries, one folder each (empty for now)
└── COLCON_IGNORE      # tells colcon to skip this folder
```

`.pio/` holds the build output and the downloaded libraries. It is generated
and git-ignored.

## Commands

Run them from this folder, with the board plugged in over USB.

```bash
pio run                 # compile only
pio run --target upload # compile and flash the board
pio device monitor      # open the serial monitor (Ctrl+C to quit)
pio device list         # show the detected serial ports
```

In VS Code the same actions are the icons in the blue PlatformIO status bar
at the bottom: check mark = build, arrow = upload, plug = monitor.

## Design: thin firmware, smart host

The Arduino only **reads sensors and drives motors**. Every decision - paths,
speeds, kinematics, homing sequences, robot state - belongs to ROS 2, which
sends commands over the USB serial link.

The only logic that stays here is immediate safety, because serial latency is
too high for it:

- stop a joint when its own limit switch closes, in that direction only;
- freeze everything while the emergency button is held down.

There is no watchdog. Nothing in the firmware notices when the host stops
talking, so a target already given is carried out whatever happens to ROS 2.
Worth adding, not written yet.

micro-ROS is not an option on this board: the ATmega2560 has 8 KB of RAM and
micro-ROS does not support AVR. The link is therefore a plain text protocol
over serial, read by a bridge node on the ROS 2 side.

## Current state

`src/main.cpp` speaks the serial protocol and is what the ROS 2 bridge talks
to. The three things that had to change for the ROS 2 link are done:

1. **`loop()` never blocks.** No `delay()` and no waiting loop. Each pass reads
   the serial port, steps every joint at most once, and sends the status lines
   when they are due, every 100 ms.
2. **The link runs at 250000 baud**, and `monitor_speed` in `platformio.ini`
   matches `Serial.begin()`.
3. **The limit switches are direction-aware.** A switch blocks only the
   direction the joint was travelling when it closed, so a joint sitting on its
   own switch can still move off it. That is what makes homing possible.

The lines it accepts and sends are listed at the top of `src/main.cpp`. The
rest of the numbers: switches debounced for 5 ms, a top speed of 400 steps per
second with 400 steps per second squared of acceleration, and the emergency
button read on D28 on every pass of `loop()`.
