---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_PLAYER_GROUP_NUM_ACTIONS

```c
// 0x446DD3A2601305CF
int _GET_PLAYER_GROUP_NUM_ACTIONS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500E50",
 "calls": 79,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "player action group (FUN_140fe7230, class 0x6FB75677 = joaat CPlayerActionGroup) -> +0xFC child count, 0 when invalid; every script loops i < result over 0xCA41C9B9C49CCCF3(group, i) (FUN_144517120: +0x100[i] -> action +0x248 handle); noun follows the bracket (GET_PLAYER_CHARACTER_HASH..GET_PLAYER_ID_FROM_PED) since GET_PLAYER_ACTION_* would sort too low"
}
```
