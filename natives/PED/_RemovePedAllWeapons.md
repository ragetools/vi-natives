---
ns: PED
aliases: ["_REMOVE_PED_ACCESSORIES"]
confidence: rage.tools estimate low
---
## _REMOVE_PED_ALL_WEAPONS

```c
// 0x85733301156C236F
void _REMOVE_PED_ALL_WEAPONS(Ped p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD4190",
 "calls": 47,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_REMOVE_PED_ALL_WEAPONS",
 "estimate_confidence": "low",
 "estimate_evidence": "weapon/inventory comp (SharedBy24_SetAmmoInClip): 140d30350(comp,2), inventory transfer of the held item; p2 runs fns shared with RESURRECT_PED/GIVE_PED_HASH_COMMAND; scripts call (ped,1,1) on spawned peds"
}
```
