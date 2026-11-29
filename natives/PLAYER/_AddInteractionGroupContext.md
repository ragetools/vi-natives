---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ADD_INTERACTION_GROUP_CONTEXT

```c
// 0x916477ADD9DAFE41
void _ADD_INTERACTION_GROUP_CONTEXT(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FBDD0",
 "calls": 237,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_ADD_INTERACTION_GROUP_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group, hash): class 0x6FB75677 group (FUN_140fe7230), hash validated in DAT_148efdb40 (FUN_1401b1e00) and queued on DAT_14a9b3e18+0x7740 (FUN_1436d8e90); renamed to the shipped group noun (_REGISTER_INTERACTION_GROUP, _IS_INTERACTION_GROUP_VALID); the table is loaded from data file type 0x1BF (FUN_141db3950 -> FUN_145acca80), its meaning (context) still a guess"
}
```
