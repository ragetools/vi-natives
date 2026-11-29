---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_FLOW_GROUP_RESET

```c
// 0xC3939178C5E11AA9
void _SET_FLOW_GROUP_RESET(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15300",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_FLOW_GROUP_RESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (group hash, int unused): thunk_FUN_142afc3b0 -> group record (142ace180) int +4 = -1, then posts event 1 for the hash to DAT_14ab7f658 (FUN_14270b4d0), the compound event queue; scripts call it with -1 before setting AD44/FC0C; the second argument is never read"
}
```
