---
ns: PLAYER
confidence: rage.tools estimate low
---
## _IS_CORE_STATE_ACTIVE

```c
// 0xF43518F1377A2AB1
BOOL _IS_CORE_STATE_ACTIVE();
```

## Return value

## Research
```json
{
 "rva": "0x04502AD0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_IS_CORE_STATE_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_142065360 returns *DAT_14a02d000 == 2: first dword of a global manager (it also holds script light records) equals state 2; one gamemodes call site gates a method on it; meaning of the state unknown"
}
```
