---
ns: MISC
aliases: ["IPL_GROUP_SWAP_IS_ACTIVE"]
confidence: rage.tools estimate low
---
## IS_AUTO_SAVE_IN_PROGRESS

```c
// 0x0F62045B14D3B3B1
BOOL IS_AUTO_SAVE_IN_PROGRESS();
```

## Return value

## Research
```json
{
 "rva": "0x0445F7F0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::IS_AUTO_SAVE_IN_PROGRESS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: 1428bcb50 scans the 24-slot savegame operation ring 1478ccca0 (count 1478ccd68) for an operation of type 0x10; shared checks it with F5B0 and CAF5 after _GET_STATUS_OF_SAVEGAME_OPERATION before saving; type 0x10 = autosave is a guess",
 "scripthook_vi_guess": "IPL_GROUP_SWAP_IS_ACTIVE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
