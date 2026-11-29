---
ns: PLAYER
confidence: rage.tools estimate low
---
## _RESET_PLAYER_MANAGER_LIMIT

```c
// 0x1801667A89FC9FD1
void _RESET_PLAYER_MANAGER_LIMIT();
```

## Research
```json
{
 "rva": "0x044FD840",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_RESET_PLAYER_MANAGER_LIMIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> thunk_FUN_142851ca0: player manager DAT_14a94b7a8 +0x188 = 100; story000, called when 0xD0D3FDB70A5FEE95(0xF5E93497 / 0xFE86C6B5) is active; field meaning open"
}
```
