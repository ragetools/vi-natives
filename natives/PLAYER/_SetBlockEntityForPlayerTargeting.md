---
ns: PLAYER
aliases: ["_SET_IS_ENTITY_BLOCKED_FOR_PLAYER_TARGETING"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_BLOCK_ENTITY_FOR_PLAYER_TARGETING

```c
// 0x4FBF328F0E1881D9
void _SET_BLOCK_ENTITY_FOR_PLAYER_TARGETING(int player, Entity p1, BOOL toggle);
```

## Parameters
* **player**:
* **p1**:
* **toggle**:

## Research
```json
{
 "rva": "0x045064C0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(player,entity,bool) -> FUN_14594c9e0: same player-info +0x10e8 subobject, second entity list +0xa8/+0xac/+0xb0 (add/remove); shared.cs guards with 0x17E9 check and calls it with 0xB755 on the same entity; exact noun guessed | third blind reading agrees: _SET_IS_ENTITY_IGNORED_FOR_PLAYER_TARGETING"
}
```
