---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_SECURITY_AREA

```c
// 0xFA91C563F03ADBB8
void _SET_VEHICLE_SECURITY_AREA(Vector3 p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A94550",
 "calls": 48,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_SECURITY_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (Vector3, bool) -> FUN_1418b4c30/0x1418b4c50: pushes a 0x7b0-byte record (coord + flag, matrices from FUN_1451d17a0) into the queue at DAT_14ab56f20+0x2ec0 (count DAT_14ab59dd4); scripts pass GET_ENTITY_COORDS of a vehicle; bracket SEARCHLIGHT..SHOOT_AT_TARGET; words guessed"
}
```
