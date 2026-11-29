---
ns: MISC
confidence: rage.tools estimate low
---
## _AMBIENT_FEATURE_SET_STATE

```c
// 0xD317566F3DD50699
void _AMBIENT_FEATURE_SET_STATE(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044BCBF0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_AMBIENT_FEATURE_SET_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (value, id, bool); 142637410 under lock 0x1476d0288: record by id (142637350), stores (value, bool) at +0xc/+0x10 and posts message 0x12BAD7BD; toggled with _SET/_REMOVE_PED_BLACKBOARD_BOOL; same table as 0x08C4045CB9167622 (slot +4/+8)"
}
```
