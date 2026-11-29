---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_PICKUP_ARM_LOCKED

```c
// 0x5B8FBCE89C08F648
void _SET_VEHICLE_PICKUP_ARM_LOCKED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A941D0",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_PICKUP_ARM_LOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9c9d0: if 1438663c0(id) holds, attachment component 144e4f2e0 +0xd8 object (the tow-arm slot 0x1752 drives) byte +0x125 = bool; callers set 1 beside CREATE_MODEL_HIDE and SET_PED_CONFIG_FLAG; bracket SET_VEHICLE_PETROL_TANK_HEALTH.._SET_VEHICLE_PITCH_BIAS; words guessed"
}
```
