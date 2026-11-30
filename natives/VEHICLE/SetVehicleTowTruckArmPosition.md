---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list
---
## SET_VEHICLE_TOW_TRUCK_ARM_POSITION

```c
// 0x175210AED6D16017
void SET_VEHICLE_TOW_TRUCK_ARM_POSITION(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A94A90",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vehicle, float) -> 144a9c0e0 -> 14388a330: attachment component 144e4f2e0, tow arm object +0xd8 (flag +0x121 bit 2) with its joint list, only while nearly stationary, joint 0 target +0x38 = min + f*(max-min); scripts set 0 / 0.2 immediately before 0x0E6ECF1C245613A7 (attach to tow truck) after 0xCF8C9C9D77880E7A (is attached); GTA V name sorts in SET_VEHICLE_STRONG..SET_VEHICLE_TURRET_SPEED_THIS_"
}
```
