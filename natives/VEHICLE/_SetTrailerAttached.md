---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_TRAILER_ATTACHED

```c
// 0x2CA2B25AA4F2F072
void _SET_TRAILER_ATTACHED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A915B0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_TRAILER_ATTACHED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> 144a9fc10 -> 1438a0880(CVehicle), body not read; callers duitractor, robbergetvehicle beside ATTACH_ENTITY_TO_ENTITY_PHYSICALLY and IS_ENTITY_ATTACHED; name only placed in (0x79C3, SET_TRAIN_CRUISE_SPEED)"
}
```
