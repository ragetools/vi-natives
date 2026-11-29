---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_CURRENT_PLAYER_ID

```c
// 0x726FFB7950D1EB82
unsigned int _GET_CURRENT_PLAYER_ID();
```

## Return value

## Research
```json
{
 "rva": "0x044FEFD0",
 "calls": 793,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "() -> u32: FUN_1420f4e60 finds the record of the local player ped (FUN_140bf0840) in the player manager DAT_14a94b7a8 table (+0x150, stride 0x170, FUN_1451ccaf0) and returns its key +4; SET_PLAYER_CONTROL and 0xCCFB5B18 take that key first, and 0x6FD083FF takes joaat(\"jason\")/joaat(\"lucia\") as the same kind of id; bracket GET_CGOFFSET..GET_ENTITIES*"
}
```
