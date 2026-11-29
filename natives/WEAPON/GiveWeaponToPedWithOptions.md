---
ns: WEAPON
aliases: ["VI_GIVE_ITEM_TO_PED_ASYNC"]
confidence: rage.tools estimate medium
---
## GIVE_WEAPON_TO_PED_WITH_OPTIONS

```c
// 0xF6B90B9A3B4F8493
Any GIVE_WEAPON_TO_PED_WITH_OPTIONS(Entity p0, Any p1, Any p2, Any p3, Any p4, Any p5, Any p6, Any p7, int p8);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:
* **p8**:

## Return value

## Research
```json
{
 "rva": "0x04A87F20",
 "calls": 231,
 "arg_cells": 10,
 "return_cells": 1,
 "estimate": "WEAPON::GIVE_WEAPON_TO_PED_WITH_OPTIONS",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: RDR2 name, not taken; (ped, options struct, ...) -> result: the struct carries a weapon preset item and add reason \"Given\" (0x931119C0), FUN_14192ce10 gives it; sorts after _GIVE_WEAPON_COLLECTION_TO_PED and before HAS_INSTANT_FILL_VEHICLE_POPULATION_FINISHED; GIVE_WEAPON_TO_PED does not fit 10 cells; first-pass reading kept, nothing new",
 "scripthook_vi_guess": "VI_GIVE_ITEM_TO_PED_ASYNC",
 "scripthook_vi_confidence": "inferred-medium"
}
```
