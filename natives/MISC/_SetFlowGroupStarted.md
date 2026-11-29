---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_FLOW_GROUP_STARTED

```c
// 0xC6C58556C9D87144
void _SET_FLOW_GROUP_STARTED(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C15350",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_FLOW_GROUP_STARTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash): thunk_FUN_142afc330 -> group record byte +0 set to 1 once, then posts event 0 to DAT_14ab7f658; called with 0x7F850CC4 then 0x8B744E64 and _ADD_TERRITORY_ACTIVITY on a compound; sibling of C393 (event 1); before SET_GAMEPLAY_CAM_MAX_MOTION_BLUR_STRENGTH_THIS_UPDATE"
}
```
