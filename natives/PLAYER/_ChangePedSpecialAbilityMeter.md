---
ns: PLAYER
aliases: ["VI_CHARGE_SPECIAL_ABILITY"]
confidence: rage.tools exe-behaviour-medium
---
## _CHANGE_PED_SPECIAL_ABILITY_METER

```c
// 0x8C63A2329E25363C
void _CHANGE_PED_SPECIAL_ABILITY_METER(Entity p0, int p1, float p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044FCBF0",
 "calls": 55,
 "arg_cells": 6,
 "return_cells": 0,
 "evidence": "(ped, slot 0/1, float, bool, bool): FUN_141248370(ped) special-ability component, slot +0x70+i*8; FUN_145ab5220 clamps the value to [0,1], multiplies by the max (+0x38/+0x3C, bool2 picks) and calls the ability's vfunc +0x38; scripts use (ped,0,1.0) after _IS_SPECIAL_ABILITY_ACTIVE and 0xCB46 meter <= 0.65 to refill; verb kept below CHANGE_PLAYER_ for the bracket",
 "scripthook_vi_guess": "VI_CHARGE_SPECIAL_ABILITY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
