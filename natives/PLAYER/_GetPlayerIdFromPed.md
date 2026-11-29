---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _GET_PLAYER_ID_FROM_PED

```c
// 0x2169896E21509C68
int _GET_PLAYER_ID_FROM_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501160",
 "calls": 174,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(Ped) -> player id: entity resolved as CPed (class 0x94821659), FUN_144516da0 -> FUN_1451ccaf0 finds its record in the player manager table and returns key +4 (what 0x726FFB79 returns for the local ped); scripts pass PLAYER_PED_ID() and give the result to SET_PLAYER_CONTROL/0xCCFB5B18; sorts GET_PLAYER_GROUP < ID < GET_PLAYER_INDEX"
}
```
