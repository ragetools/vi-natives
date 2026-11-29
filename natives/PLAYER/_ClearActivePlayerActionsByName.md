---
ns: PLAYER
confidence: rage.tools estimate low
---
## _CLEAR_ACTIVE_PLAYER_ACTIONS_BY_NAME

```c
// 0xFCD4AB663A57F260
void _CLEAR_ACTIVE_PLAYER_ACTIONS_BY_NAME();
```

## Research
```json
{
 "rva": "0x044FD880",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "PLAYER::_CLEAR_ACTIVE_PLAYER_ACTIONS_BY_NAME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> FUN_1436ddfb0(library): for each active action in +0xB0 (count +0xAC) whose name +0x24 is 0x1A3D21D8 or 0xE7298C29 calls FUN_1436de010; 0xE7298C29 is a name 0xDFE5F354C7FB0E05 tests; alternative to 0xEE56 at the same call site"
}
```
