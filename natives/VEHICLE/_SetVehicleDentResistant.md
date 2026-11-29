---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_DENT_RESISTANT

```c
// 0x0EF09C0BCE05C4AD
void _SET_VEHICLE_DENT_RESISTANT(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A929E0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_DENT_RESISTANT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9e300: damage component 0x1 (144db7a10) -> 143d52200(comp, bool); one call (dirtracerfinale) beside SET_VEHICLE_CAN_BREAK, SET_DOOR_ALLOWED_TO_BE_BROKEN_OFF, SET_VEHICLE_STRONG; bracket SET_VEHICLE_DENSITY_MULTIPLIER_THIS_FRAME..0xD1C9"
}
```
