---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_IS_FOLLOWING_PED

```c
// 0x73E621B80D6D9247
Entity _GET_PED_IS_FOLLOWING_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCCEB0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "ped -> entity: comp FUN_144f02de0, FUN_144f02e30(x, 0), id +0xe80 -> FUN_144f3a220 -> handle; script: if the partner's value is not the player, SET_PED_AS_GROUP_MEMBER into the player's group; sorts after GET_PED_IS_DOING_COMBAT_ROLL, before GET_PED_IS_GRAPPLING"
}
```
