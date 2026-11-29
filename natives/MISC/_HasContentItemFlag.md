---
ns: MISC
confidence: rage.tools estimate low
---
## _HAS_CONTENT_ITEM_FLAG

```c
// 0x91F71D5FF7D9FD87
BOOL _HAS_CONTENT_ITEM_FLAG(int p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CD3770",
 "calls": 15,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "MISC::_HAS_CONTENT_ITEM_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int hash, 2-cell value converted by FUN_145335670, int hash) -> FUN_142b357a0 lookup in the 0x50-byte-entry hash map DAT_1492dff90/98 (the map 0x42123B tests for presence) then FUN_142b32f00; third arg a literal hash (0xC9640383, 0x8E75A817, 0x9D6D8FB4); called near UNLOCK_IS_UNLOCKED and _ITEMDATABASE_*; meaning of the map not identified"
}
```
