---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_FLAG_SET_IN_GAME_STATE

```c
// 0x81CF99FFBB51FFFD
BOOL _IS_FLAG_SET_IN_GAME_STATE();
```

## Return value

## Research
```json
{
 "rva": "0x04502BD0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_FLAG_SET_IN_GAME_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: thunk_FUN_1409d8420 (halts; disassembly) passes byte DAT_147b943c8 +0x17a to FUN_140005970; nothing further established"
}
```
