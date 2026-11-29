---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLEAR_PLAYER_MANAGER_VALUE

```c
// 0x415CCE4D7FD22084
void _CLEAR_PLAYER_MANAGER_VALUE();
```

## Research
```json
{
 "rva": "0x044FD800",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_PLAYER_MANAGER_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> thunk_FUN_142851cc0: player manager DAT_14a94b7a8 +0x18C = 0; story000 only; no reader of +0x18C found; 0x1801 next to it writes +0x188 = 100"
}
```
