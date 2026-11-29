---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _CHANGE_PLAYER_TO_PED

```c
// 0x0AB768C90340657C
BOOL _CHANGE_PLAYER_TO_PED(int p0, Entity p1, BOOL p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x044FCEA0",
 "calls": 9,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(player, ped, bool, bool, bool) -> bool: local player and CPed resolved, FUN_14284a940(player manager FUN_145506990, ped, b1, b2) switches the player to that ped; scripts pass _GET_PERSCHAR_PED_INDEX(...) when the current character is not player_jason 0x072B3FF4; sorts after _CHANGE_PLAYER_PERSCHAR_ASYNC; the list name CHANGE_PLAYER_PED is held by 0xF4F8302A9720DDC6 (0x445C5A0)"
}
```
