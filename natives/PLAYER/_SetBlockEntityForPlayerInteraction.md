---
ns: PLAYER
aliases: ["_SET_IS_ENTITY_BLOCKED_FOR_PLAYER_INTERACTION"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_BLOCK_ENTITY_FOR_PLAYER_INTERACTION

```c
// 0xB75562FC1AFDD722
void _SET_BLOCK_ENTITY_FOR_PLAYER_INTERACTION(int player, Entity p1, BOOL toggle);
```

## Parameters
* **player**:
* **p1**:
* **toggle**:

## Research
```json
{
 "rva": "0x04506440",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(player,entity,bool) -> FUN_14594cc90: player-info +0x10e8 subobject list at +0xb8/+0xbc/+0xc0; true pushes the entity handle, false removes it; shared.cs guards with 0xD77E 'is already' check; twin list of 0x4FBF; sorts before SET_DRIVE_ARTICULATED_JOINT family | third blind reading agrees: _SET_IS_ENTITY_IGNORED_FOR_PLAYER_INTERACTION"
}
```
