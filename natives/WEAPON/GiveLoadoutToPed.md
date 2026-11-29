---
ns: WEAPON
confidence: rage.tools estimate medium
---
## GIVE_LOADOUT_TO_PED

```c
// 0xCAC8B3FE410DB19E
Any GIVE_LOADOUT_TO_PED(Entity p0, unsigned int p1, unsigned int p2, Any p3, int p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Return value

## Research
```json
{
 "rva": "0x04A87E00",
 "calls": 44,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "WEAPON::GIVE_LOADOUT_TO_PED",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: GTA V name, sorts between GET_WEAPONTYPE_GROUP and _GIVE_WEAPON_COLLECTION_TO_PED, untaken; CPed, two hashes (literal \"LoadOut\"/loadout_default and loadout ids like 0x066532DD), cancellation token, caller line -> returns a Task (async give through 144aa9650)"
}
```
