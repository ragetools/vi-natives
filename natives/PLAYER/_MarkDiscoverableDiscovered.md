---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _MARK_DISCOVERABLE_DISCOVERED

```c
// 0x99F1DCCA3222B48B
void _MARK_DISCOVERABLE_DISCOVERED(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04503EA0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(player, type, name hash) -> void: FUN_1445151f0 resolves the player (FUN_1404b0330) and calls FUN_142847290 on manager DAT_1478b0768 (FUN_14161fd90), which adds the hash to its per-type set (FUN_1436004d0, 7 types); scripts pass exactly the (type, hash) GET_DISCOVERABLE_NAME_HASH_AND_TYPE_FOR_ENTITY returns, cf. RDR2 SET_PLAYER_HAS_DISCOVERED_CHARACTER_NAME_SP, which cannot sort here; verb chosen"
}
```
