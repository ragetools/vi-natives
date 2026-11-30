---
ns: MISC
confidence: rage.tools estimate low
---
## _ACKNOWLEDGE_STATE_CHANGES_ALL

```c
// 0x503AFB4257B7612A
void _ACKNOWLEDGE_STATE_CHANGES_ALL();
```

## Research
```json
{
 "rva": "0x044FBA40",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_ACKNOWLEDGE_STATE_CHANGES_ALL",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1457d1970 loops the child array 0x147bc4780 (count 0x147bc477c) and runs FUN_1418939e0 on each: byte +0x38 = 1 and global 0x149df77c8 = 0; one call in shared.cs; system unidentified."
}
```
