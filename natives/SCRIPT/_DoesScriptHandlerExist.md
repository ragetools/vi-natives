---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _DOES_SCRIPT_HANDLER_EXIST

```c
// 0x9552894B7CC68A7F
BOOL _DOES_SCRIPT_HANDLER_EXIST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044FE5C0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SCRIPT::_DOES_SCRIPT_HANDLER_EXIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (handle) -> bool: thunk_FUN_140ea6c30 scans the 0x18-byte table DAT_147bc4e38 (count DAT_147bc4e34) for entry +0 == handle and returns entry +8 > 0; the same table 0xCF43 / 0xD833 / 0x8EF2 search by id (entry +4); shared guards removal of its own record with it; noun invented"
}
```
