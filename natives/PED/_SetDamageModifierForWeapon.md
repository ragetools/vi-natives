---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_DAMAGE_MODIFIER_FOR_WEAPON

```c
// 0x8260873322470EBB
void _SET_DAMAGE_MODIFIER_FOR_WEAPON(Entity p0, unsigned int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD60D0",
 "calls": 20,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped,hash,float): hash validated by weapon-info lookup FUN_1401a1810, stored in map +0xa0/+0xa8 keyed by weapon hash; FUN_143ba5340 multiplies attacker damage by map[weapon+0x20]; sorts after ..._FOR_WEAPON_GROUP because '_' < end of name"
}
```
