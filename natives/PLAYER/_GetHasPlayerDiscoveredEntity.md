---
ns: PLAYER
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_HAS_PLAYER_DISCOVERED_ENTITY

```c
// 0x17E941E849DD4541
BOOL _GET_HAS_PLAYER_DISCOVERED_ENTITY(Player player, Entity p1);
```

## Parameters
* **player**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FF880",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "FUN_145857370: same component +0x10E8, membership of the entity in handle list +0xAC/+0xB0; scripts use it for discoverable categories 1, 2 and 4 with PLAYER.GET_PLAYER_INDEX() | third blind reading agrees: _GET_HAS_PLAYER_TRACKED_ENTITY"
}
```
