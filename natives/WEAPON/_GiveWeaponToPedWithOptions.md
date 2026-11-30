---
ns: WEAPON
aliases: ["VI_GIVE_ITEM_TO_PED_ASYNC", "GIVE_WEAPON_TO_PED_WITH_OPTIONS"]
confidence: rage.tools exe-ghidra-medium
---
## _GIVE_WEAPON_TO_PED_WITH_OPTIONS

```c
// 0xF6B90B9A3B4F8493
Any _GIVE_WEAPON_TO_PED_WITH_OPTIONS(Entity p0, Any* options, Any p2, Any* p3, Any p4, Any p5, Any p6, Any p7, int typeHandle);
```

## Parameters
* **p0**:
* **options**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **typeHandle**:

## Return value

## Research
```json
{
 "rva": "0x04A87F20",
 "calls": 231,
 "arg_cells": 10,
 "return_cells": 1,
 "evidence": "entity + 6-cell options struct (preset item, add reason Given, flags) + cancel token -> 14192ce10 gives the item, reaches ammo/max-ammo/infinite-ammo code; 249 awaited call sites; RDR2 name",
 "estimate": "WEAPON::GIVE_WEAPON_TO_PED_WITH_OPTIONS",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: RDR2 name, not taken; (ped, options struct, ...) -> result: the struct carries a weapon preset item and add reason \"Given\" (0x931119C0), FUN_14192ce10 gives it; sorts after _GIVE_WEAPON_COLLECTION_TO_PED and before HAS_INSTANT_FILL_VEHICLE_POPULATION_FINISHED; GIVE_WEAPON_TO_PED does not fit 10 cells; first-pass reading kept, nothing new",
 "scripthook_vi_guess": "VI_GIVE_ITEM_TO_PED_ASYNC",
 "scripthook_vi_confidence": "inferred-medium"
}
```
