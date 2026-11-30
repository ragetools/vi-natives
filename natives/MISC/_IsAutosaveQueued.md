---
ns: MISC
aliases: ["IPL_GROUP_SWAP_IS_ACTIVE", "IS_AUTO_SAVE_IN_PROGRESS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_AUTOSAVE_QUEUED

```c
// 0x0F62045B14D3B3B1
BOOL _IS_AUTOSAVE_QUEUED();
```

## Return value

## Research
```json
{
 "rva": "0x0445F7F0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "Scans a 24-slot ring queue for an entry of kind 0x10; script returns early from the autosave path when true | third blind reading agrees: _IS_AUTOSAVE_QUEUED",
 "scripthook_vi_guess": "IPL_GROUP_SWAP_IS_ACTIVE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
