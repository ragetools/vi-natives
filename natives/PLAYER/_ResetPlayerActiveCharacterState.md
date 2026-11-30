---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _RESET_PLAYER_ACTIVE_CHARACTER_STATE

```c
// 0xCBF2E7041A83E514
void _RESET_PLAYER_ACTIVE_CHARACTER_STATE(int player);
```

## Parameters
* **player**:

## Research
```json
{
 "rva": "0x04505AD0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(player): finds the player character record, restores 237 table entries via the config-flag setter, clears task bits, resets melee/injured state; shared.cs calls it with _GET_PLAYER_ID_FROM_PLAYER_CHARACTER_HASH",
 "estimate": "PLAYER::_RESET_PLAYER_ACTIVE_CHARACTER_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player id) -> void: FUN_144512f80 finds the player-manager character record (FUN_141b36c20) and passes its first field to FUN_142848140, a pooled-handle resolve (DAT_14abb6918) then FUN_142848190; one call with _GET_PLAYER_ID_FROM_PLAYER_CHARACTER_HASH before persistent-character work; what is reset is unknown"
}
```
