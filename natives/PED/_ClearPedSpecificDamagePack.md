---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_PED_SPECIFIC_DAMAGE_PACK

```c
// 0xD34A375954DCB0DA
void _CLEAR_PED_SPECIFIC_DAMAGE_PACK(Entity p0, unsigned int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BC83C0",
 "calls": 44,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped, damage-pack hash, bool): FUN_144bee440 walks the ped damage manager (FUN_140938fd0) decals matching the pack def (FUN_144ef6ea0(hash)), removes them (bool 0) or fades them (FUN_1439e0610 -1.0), then drops pending (ped,hash) entries from DAT_14ab03028; call sites clear a pack right before APPLY_PED_DAMAGE_PACK with the same hash; SPECIFIC chosen to sort between MIN_.. and SWEAT"
}
```
