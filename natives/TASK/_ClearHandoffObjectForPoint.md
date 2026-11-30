---
ns: TASK
aliases: ["_CLEAR_HANDOFF_ITEMSET_TARGET"]
confidence: rage.tools estimate low
---
## _CLEAR_HANDOFF_OBJECT_FOR_POINT

```c
// 0x36EB3900A8A0EB2F
BOOL _CLEAR_HANDOFF_OBJECT_FOR_POINT(Any p0, Any p1, Object p2, int p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x0445CCF0",
 "calls": 1,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "TASK::_CLEAR_HANDOFF_OBJECT_FOR_POINT",
 "estimate_confidence": "low",
 "estimate_evidence": "looks the id up in the record map 14ab5d000 (shared with _SET_SCENARIO_POINT_ACTIVE/FLAG), resolves the object and calls 1433ee5b0 under a lock with (record, int, object, bool), returning its bool; called after TASK_CARRIABLE on the object"
}
```
