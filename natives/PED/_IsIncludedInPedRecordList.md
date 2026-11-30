---
ns: PED
aliases: ["_IS_IN_VIEW_OF_PLAYER"]
confidence: rage.tools estimate low
---
## _IS_INCLUDED_IN_PED_RECORD_LIST

```c
// 0xFB7F68BFFB948678
BOOL _IS_INCLUDED_IN_PED_RECORD_LIST(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04502E00",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_INCLUDED_IN_PED_RECORD_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves the ped and FUN_141986730 searches the 0x30-byte record table DAT_1499aac20 (count aac28) for its +0x9c id, true if found; the one script keeps the ped (returns false) when it is in the list; list purpose unknown"
}
```
