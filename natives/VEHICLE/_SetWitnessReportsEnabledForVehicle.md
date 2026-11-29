---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_WITNESS_REPORTS_ENABLED_FOR_VEHICLE

```c
// 0x05ACF97CB2FF90DC
void _SET_WITNESS_REPORTS_ENABLED_FOR_VEHICLE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A954A0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_WITNESS_REPORTS_ENABLED_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9b010: if component 1403ddb40 exists, 1403dd960(comp, 0xd, !bool); otherwise, when disabling, queues component 0x17 (140651480, callback 144a9b110) unless 144fc3a80; callers set 0 beside SET_ENTITY_PROOFS, _CREATE_SHOCKING_EVENT, TASK_FLEE_PED; words from the earlier estimate"
}
```
