---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_ACTIVITY_END

```c
// 0x629D2BBBEED19861
void _TELEMETRY_ACTIVITY_END(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CABF0",
 "calls": 27,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_ACTIVITY_END",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (handle, bool) -> FUN_145b83cc0: looks the handle up in the record store locked by DAT_1498c0e70 (FUN_141d96570, FUN_141d965d0) and, when found and the bool is false, finishes it (FUN_145b83d10); scripts call it on p0->f_8->f_140 before setting field 6; TELEMETRY is the only list family between TASK_W and TEXT_BLOCK_DELETE, not proven"
}
```
