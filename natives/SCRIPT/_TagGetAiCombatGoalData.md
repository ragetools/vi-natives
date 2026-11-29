---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_AI_COMBAT_GOAL_DATA

```c
// 0x046647A0E676706E
BOOL _TAG_GET_AI_COMBAT_GOAL_DATA(unsigned int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04466430",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_AI_COMBAT_GOAL_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (tag, scope, &out) -> 1429eec20 (scope list +0x178/+0x180, stride 0x34) then 142e88e50 copies a large struct; scripts call it in the branch where the tag record type == 0x162E1A24 = joaat(combatgoal) and read f_18==4; the combat goal noun is solid, AI_ only keeps it before shipped _TAG_GET_AREA"
}
```
