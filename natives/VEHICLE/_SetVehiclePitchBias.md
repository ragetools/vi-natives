---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_PITCH_BIAS

```c
// 0x112FE25D2FF11EC7
void _SET_VEHICLE_PITCH_BIAS(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A94230",
 "calls": 24,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, float) -> FUN_144a9c970: component FUN_144ec2d10 float +0x104; always called beside 0x6709 (float +0x100), SET_VEHICLE_STEER_BIAS and 0x004E/0x1003 with the same values (1.0 / 0 / 0.57 / -0.5), reset to 0 in water; SET_VEHICLE_P bracket (PETROL_TANK_HEALTH..PROVIDES_COVER) fits PITCH, its pair fits ROLL"
}
```
