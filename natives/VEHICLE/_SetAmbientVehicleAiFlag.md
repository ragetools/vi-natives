---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_AMBIENT_VEHICLE_AI_FLAG

```c
// 0xAA47986C76046EAA
void _SET_AMBIENT_VEHICLE_AI_FLAG(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8E0B0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_AMBIENT_VEHICLE_AI_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bit) -> sets the bit in word +8 of component 144db6340+0x5f8 and in +0x3030 of the driver AI (0x30011 via 141155000); only sets; twin 0x9329 sets word +4/+0x302c; clear twins 0xBFF4BED033D87F63 / 0xC94FBBCAD4B9A1F2 sit just before _CLEAR_AMBIENT_VEHICLE_RANGE_MULTIPLIER, so both sides sort X < Y < AMBIENT_VEHICLE_RANGE (x20's _CLEAR_AI_/_CLEAR_ALLOW_ names cannot have SET"
}
```
