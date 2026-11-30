---
ns: VEHICLE
aliases: ["_TRIGGER_VEHICLE_SWERVE"]
confidence: rage.tools exe-ghidra-consensus
---
## _TRIGGER_SCRIPTED_VEHICLE_SWERVE

```c
// 0xDC8C88C37BC1E494
void _TRIGGER_SCRIPTED_VEHICLE_SWERVE(Vehicle p0, BOOL direction);
```

## Parameters
* **p0**:
* **direction**:

## Research
```json
{
 "rva": "0x04A96470",
 "calls": 27,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Fills a parameter block (-1, 1,1,1, flags, bool) and calls 1459ac480 on the vehicle, which drives the wheels/steer/brake path (shared with SET_VEHICLE_STEER_BIAS, SET_VEHICLE_BRAKE). Scripts pass a random bool as the side. Must sort before TRIGGER_TRAIN_WHISTLE. | blind second reading: _TRIGGER_SCRIPTED_VEHICLE_EFFECT"
}
```
