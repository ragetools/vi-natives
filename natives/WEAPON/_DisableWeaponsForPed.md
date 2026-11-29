---
ns: WEAPON
confidence: rage.tools estimate low
---
## _DISABLE_WEAPONS_FOR_PED

```c
// 0x91C88489A4B3C205
void _DISABLE_WEAPONS_FOR_PED(Entity p0, BOOL p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A80B10",
 "calls": 231,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "WEAPON::_DISABLE_WEAPONS_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool, int) FUN_144ab6100(0,...) sets bit 25 of +0x10 in FUN_144eda820 and issues the weapon request; pair 0xF3EC1BE5 clears it; RDR2 INVENTORY_DISABLE_WEAPONS/INVENTORY_ENABLE_WEAPONS name the same pair but sort outside the bracket (after SET_DISABLE_VEHICLE_PETROL_TANK_FIRES 0x4a80930, before DOES_VEHICLE_HAVE_ROOF)"
}
```
