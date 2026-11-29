---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_EVENT_GROUP_TIME

```c
// 0x4390F967CB756C77
void _SET_EVENT_GROUP_TIME(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15080",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_EVENT_GROUP_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash, int): thunk_FUN_142afc480 -> same group record, int +4; the caller passes _GET_SECONDS_SINCE_BASE_YEAR(); C393 resets the same field to -1; the getters of +0xc/+8/+4 are 29D2, 6FE0, 9DE5, just before GET_FACTION_STANDING.., in the same field order"
}
```
