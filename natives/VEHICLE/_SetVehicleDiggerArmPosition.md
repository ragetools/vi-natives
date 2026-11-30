---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _SET_VEHICLE_DIGGER_ARM_POSITION

```c
// 0xD1C9210493224FBF
void _SET_VEHICLE_DIGGER_ARM_POSITION(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92A40",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, float) -> 144a9e230: for every type-3 part of component 0x15 (the arm whose joint limits 0x4491 sets): if 144e258f0(veh)+0x156 == 1 writes axis 1 target +0x38 directly, else 142500120(part, value); vehicle setup by model passes 1.0 / 0.4 with 0xE658 and 0x2EC8; GTA V's SET_VEHICLE_BULLDOZER_ARM_POSITION is the analogue but sorts outside SET_VEHICLE_DENSITY_MULTIPLIER_THIS_FRAME..SET_VEHI"
}
```
