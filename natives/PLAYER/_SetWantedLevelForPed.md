---
ns: PLAYER
aliases: ["VI_RAISE_PLAYER_WANTED_LEVEL"]
confidence: rage.tools exe-behaviour-medium
---
## _SET_WANTED_LEVEL_FOR_PED

```c
// 0x88C97E5E37D82C5F
void _SET_WANTED_LEVEL_FOR_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91DB0",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, wanted level): FUN_143e952c0 -> FUN_142367480(ped, level, 1, 1, 1) reads the ped's incident (FUN_140e4f330, level +0xb224) and raises the max wanted level when needed (thunk_FUN_14582f080); scripts pass 4 or GET_PLAYER_WANTED_LEVEL - 1 for the player; GTA V SET_PLAYER_WANTED_LEVEL sorts outside the bracket SET_TIME_SCALE..SET_WEATHER_TYPE",
 "scripthook_vi_guess": "VI_RAISE_PLAYER_WANTED_LEVEL",
 "scripthook_vi_confidence": "inferred-medium"
}
```
