---
ns: PLAYER
aliases: ["_OVERRIDE_PLAYER_RAGDOLL_MODE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _OVERRIDE_PLAYER_STATE_HASH

```c
// 0xFB9613A8A15AECAF
void _OVERRIDE_PLAYER_STATE_HASH(Player player, Hash stateHash);
```

## Parameters
* **player**:
* **stateHash**:

## Research
```json
{
 "rva": "0x04504240",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Writes the int to +0xc0c of the local player ped component 0x33 (FUN_144da6540). Only calls: wheelchair escape with 0x5F6F612F right after SET_PED_CONFIG_FLAG 789. What the hash selects is unknown. | third blind reading agrees: _OVERRIDE_PLAYER_STYLE_HASH"
}
```
