---
ns: PLAYER
aliases: ["VI_GET_PLAYER_SPECIAL_ABILITY_AMOUNT"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_PLAYER_SPECIAL_ABILITY_METER

```c
// 0xCB46515410D66217
float _GET_PLAYER_SPECIAL_ABILITY_METER(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04501440",
 "calls": 14,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, slot) -> float: FUN_141248370(ped) special-ability component, slot +0x70+i*8 non-null -> FUN_140388c40 +0x40; scripts compare it to 0.65 after IS_SPECIAL_ABILITY_ACTIVE(ped, 0) before refilling with 0x8C63; sorts GET_PLAYER_PED..GET_PLAYER_TARGET_ENTITY",
 "scripthook_vi_guess": "VI_GET_PLAYER_SPECIAL_ABILITY_AMOUNT",
 "scripthook_vi_confidence": "inferred-medium"
}
```
