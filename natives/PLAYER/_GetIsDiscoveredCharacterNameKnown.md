---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_IS_DISCOVERED_CHARACTER_NAME_KNOWN

```c
// 0xA76AA64F6CC38FB0
BOOL _GET_IS_DISCOVERED_CHARACTER_NAME_KNOWN(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044FF980",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(player, type, nameHash) -> bool: FUN_144517d60 = thunk_FUN_141c47560 OR thunk_FUN_141c47620 on the player FUN_14161fd90 object; the second test is all _GET_HAS_PLAYER_DISCOVERED_CHARACTER_NAME_SP (FUN_1420f4e20) does; fed by GET_DISCOVERABLE_NAME_HASH_AND_TYPE_FOR_ENTITY, false leads to _SET_PLAYER_HAS_DISCOVERED_CHARACTER_NAME_SP; what the first test adds is open"
}
```
