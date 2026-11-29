---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_TABLE_ENTRY_LIST

```c
// 0xE6730FDAA0BDEE03
Entity _GET_TABLE_ENTRY_LIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD35A0",
 "calls": 20,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_TABLE_ENTRY_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int key) -> {ptr +8, count +4, element size 4} span from the 0x190-byte map (+0x78/+0x80) of the same singleton DAT_1492dfb80 (FUN_142f744e0); scripts iterate it with native.func_0271C3 / func_0271B7 on record f_8 from 0x83680C18; subsystem not identified; sorts before _GET_YEAR_FROM_SECONDS"
}
```
