---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_DAMAGE_MODIFIER_FOR_DAMAGE_TYPE

```c
// 0x382010F8E2E729CB
void _SET_DAMAGE_MODIFIER_FOR_DAMAGE_TYPE(Entity p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD5FB0",
 "calls": 63,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped,int,float): ped damage-modifier component (FUN_144eda820->FUN_14578f8a0) per-damage-type table, 19 entries of 0xc, float at +0xe0+type*0xc; damage calc FUN_143ba5340 multiplies the ATTACKER's damage by it (getter FUN_143ba44a0, default 1.0); the same calc uses +8 written by SET_PED_TO_PLAYER_WEAPON_DAMAGE_MODIFIER; the family sorts SET_DAMAGE_* inside (SET_CREATE_RANDOM_COPS, SET_DRIVER_ABILI"
}
```
