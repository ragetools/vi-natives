---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_PLAYER_THIRD_PERSON_AIMING

```c
// 0xFC9DAA97C5BAA3B1
BOOL _IS_PLAYER_THIRD_PERSON_AIMING();
```

## Return value

## Research
```json
{
 "rva": "0x045034B0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_PLAYER_THIRD_PERSON_AIMING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: thunk_FUN_1407fe9a0 (halts; disassembly) = byte +0x10 of DAT_149276d20 if that object exists, else byte +0x10 of DAT_149276d48; the aiming reading is the earlier estimate, not shown"
}
```
