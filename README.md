# ArduPilot Robot Lawnmower

**Status:** In progress · **Category:** Robotics

18 x 20 in skid-steer rover with twin 8 in cutting blades, guided by ArduRover.

## Hardware
- Radiolink CrossFlight flight controller (MicoAir743v2 planned)
- 2x 12 V 37 mm geared drive motors, Radiolink CL9030 brushed ESCs
- 2x 775/755 blade motors with 8 in blades
- SEQURE M10 GPS + QMC5883L compass
- Radiolink T8FB / R8EF SBUS, MicoAir 915 MHz telemetry
- RunCam / 1200TVL FPV camera with OSD

## Software
- ArduRover 4.6.3
- Mission Planner (Radiolink build)
- Earlier Pi 4 + Motoron prototype scripts (this repo)

## Features
- Skid steering: MAIN OUT 1 left (SERVO1_FUNCTION=73), MAIN OUT 3 right (SERVO3_FUNCTION=74)
- RTK corrections via NTRIP from the backyard base

## Next steps
- [ ] Resolve GPS status 0 / serial port config
- [ ] FPV OSD + telemetry overlay
- [ ] Upgrade to MicoAir743v2

## Code
Source runs on: **Pi 4 prototype + ArduPilot param files**. Push updates from that machine with [`sync-to-github.sh`](https://github.com/sagescolorado/sagescolorado.github.io/blob/main/tools/sync-to-github.sh):

```bash
./sync-to-github.sh sagesmower /path/to/project
```

## Secrets
Wi-Fi, MQTT, API keys and tokens live in a git-ignored `.env` (see `.env.example`) — never in committed code.

---
Part of the [Sages Colorado project portfolio](https://sagescolorado.github.io/).
