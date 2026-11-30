---
ns: VEHICLE
confidence: rage.tools exe-behaviour+list-medium
---
## LOWER_FORKLIFT_FORKS

```c
// 0x5B0D1BD10525D76C
void LOWER_FORKLIFT_FORKS(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A8BB50",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "GTA V (Vehicle) -> void, not taken, sorts IS_WEAPON_VALID..MAKE_PED_DROP_ALL_WEAPONS; code: archetype +0x413 bit 0x20, articulated-parts component 0x15 (14518cf60) list +0x24/+0x28, each part of type 0 (vfunc +0x40) gets target -1.0 (142503420); the same component is driven by _SET_VEHICLE_ARTICULATED_JOINT_TARGET",
 "scripthook_vi_guess": "LOWER_FORKLIFT_FORKS",
 "scripthook_vi_confidence": "inferred-medium"
}
```
