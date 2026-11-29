---
ns: PED
aliases: ["VI_GET_PED_VITAL"]
confidence: rage.tools exe-behaviour-medium
---
## _GET_PED_ARMOUR_ON_BODY_PART

```c
// 0x8A0D044446E8FB87
float _GET_PED_ARMOUR_ON_BODY_PART(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCB960",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped, part) -> float: FUN_142b84b60(ped, part) record, returns +0 when an item is at +0x10, else -1; script maps hashes head/LeftArm/RightArm/leftleg/rightleg to 0,2..5 (torso 1), subtracts damage and writes back with 0xD407; GTA V GET_PED_ARMOUR takes no part",
 "scripthook_vi_guess": "VI_GET_PED_VITAL",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
