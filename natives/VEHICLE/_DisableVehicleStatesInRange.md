---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _DISABLE_VEHICLE_STATES_IN_RANGE

```c
// 0x3DC6DBB87789B026
void _DISABLE_VEHICLE_STATES_IN_RANGE(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A80A50",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_DISABLE_VEHICLE_STATES_IN_RANGE",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle fire/damage component (getter shared with STOP_ENTITY_FIRE): walks up to 32 model entries and clears bit i of the mask +0x13c for each whose [+0x10,+0x14] range contains the float, then stores it at +0x248 and sets flag 8; script passes 300.0."
}
```
