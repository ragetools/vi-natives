---
ns: WEAPON
aliases: ["_GET_PED_CURRENT_HELD_WEAPON"]
confidence: rage.tools exe-behaviour+list-medium
---
## GET_SELECTED_PED_WEAPON

```c
// 0xA8FED2547BDA3A0F
unsigned int GET_SELECTED_PED_WEAPON(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A85C40",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "GTA V name, untaken, Ped -> Hash fits 2 cells -> 1; 14213c790: ped weapon component 1450e1520 (+0x88 is the current GUID per wave3) +0x90 weapon item -> +0x28 hash; shared uses it as the fallback after the inventory list, beside _GET_DEFAULT_UNARMED_WEAPON_HASH and IS_WEAPON_A_GUN; sorts between the SAFE/SEGMENT getters and GET_SHOP_*"
}
```
