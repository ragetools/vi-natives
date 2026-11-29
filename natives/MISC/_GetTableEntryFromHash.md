---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_TABLE_ENTRY_FROM_HASH

```c
// 0x85CF5CC01E0013D5
Any _GET_TABLE_ENTRY_FROM_HASH(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD34F0",
 "calls": 62,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_TABLE_ENTRY_FROM_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &found) -> pointer into the 0x390-byte record map at +0x20/+0x28 of singleton DAT_1492dfb80 (FUN_141027e50), default record DAT_1492dfe68 when absent; the same singleton serves GET_PACKED_STAT_*_CODE and 0x83680C18; scripts read f_8/f_C/f_10/f_28 of the record; subsystem not identified"
}
```
