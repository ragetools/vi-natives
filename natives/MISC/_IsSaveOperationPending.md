---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_SAVE_OPERATION_PENDING

```c
// 0xF5B05E48C919637E
BOOL _IS_SAVE_OPERATION_PENDING();
```

## Return value

## Research
```json
{
 "rva": "0x044600C0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_SAVE_OPERATION_PENDING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: savegame state DAT_149df77c4 == 6, else any queued operation in ring 1478ccca0 whose vfunc +0x18 is true (141580e80); checked with 0F62/CAF5 before a save"
}
```
