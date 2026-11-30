---
ns: WEAPON
aliases: ["_ENABLE_WEAPONS_FOR_PED"]
confidence: rage.tools exe-ghidra-medium
---
## _ENABLE_WEAPON_SELECTION_FOR_PED

```c
// 0xF3EC1BE581569450
void _ENABLE_WEAPON_SELECTION_FOR_PED(Ped p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81440",
 "calls": 309,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "144ab6100(1, ped, b) clears bit 25 of the ped weapon component that 0x91C88489 (same worker, mode 0) sets, and posts the matching request; scripts call it when _IS_WEAPON_SELECTION_DISABLED_FOR_PED is true; 317 call sites.",
 "estimate": "WEAPON::_ENABLE_WEAPONS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool) FUN_144ab6100(1,...) clears bit 25 that 0x91C88489 sets and issues the same request; sorts DOES_VOLUME_EXIST..EXPLODE_VEHICLE; RDR2 INVENTORY_ENABLE_WEAPONS is the same operation but does not sort here"
}
```
