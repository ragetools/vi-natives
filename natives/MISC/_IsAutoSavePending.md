---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_AUTO_SAVE_PENDING

```c
// 0xCAF5A18E7A234107
BOOL _IS_AUTO_SAVE_PENDING();
```

## Return value

## Research
```json
{
 "rva": "0x0445F840",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_AUTO_SAVE_PENDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: savegame state DAT_149df77c4 == 7, else 1428bc8a0 finds an operation of type 0x12 in the same ring as 0F62; checked with 0F62/F5B0 before a save; meaning of state 7 unknown"
}
```
