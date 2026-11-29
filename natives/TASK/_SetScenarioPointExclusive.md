---
ns: TASK
confidence: rage.tools estimate low
---
## _SET_SCENARIO_POINT_EXCLUSIVE

```c
// 0x43E850F1523BAFEF
void _SET_SCENARIO_POINT_EXCLUSIVE(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04462890",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "TASK::_SET_SCENARIO_POINT_EXCLUSIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (scenario point, bool): sets bit 24 of point +0x50 to bool (141930a50 lookup); scripts enable it with _SET_SCENARIO_POINT_ACTIVE and flags 13/25 on created points, and with 0x9AC9; wording from the model estimate"
}
```
