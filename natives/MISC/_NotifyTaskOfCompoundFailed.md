---
ns: MISC
confidence: rage.tools estimate low
---
## _NOTIFY_TASK_OF_COMPOUND_FAILED

```c
// 0x6F04859F3376A6E7
void _NOTIFY_TASK_OF_COMPOUND_FAILED(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C0F810",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_NOTIFY_TASK_OF_COMPOUND_FAILED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, item hash): thunk 142afc1a0 posts compound event type 5 (14270b370(...,5,compound,item,0,0,1)) to DAT_14ab7f658; called in case 2 of a compound item state machine after 0x1D7F(...,0) when 0x90D0 is false; event meaning guessed"
}
```
