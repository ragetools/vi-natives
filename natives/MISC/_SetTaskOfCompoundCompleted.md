---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_TASK_OF_COMPOUND_COMPLETED

```c
// 0x1D7FBA4C5BE761AA
void _SET_TASK_OF_COMPOUND_COMPLETED(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C16430",
 "calls": 27,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_SET_TASK_OF_COMPOUND_COMPLETED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, item hash, BOOL): thunk_FUN_142afbd30 compares the item's counter with its maximum (+0x10, FUN_142afa010) and sets it to the maximum (BOOL) or 0 via FUN_142afbba0, which posts compound events 2 and 3 (completion changed); compoundcriminaldrugkingpin passes item hashes 0xC6E7FCB8/0xB48F5807; bracket _SET_STATE_FLAG_OF_COMPOUND..SET_TIMECYCLE_MODIFIER"
}
```
