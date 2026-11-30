---
ns: WEAPON
confidence: rage.tools exe-ghidra-official
---
## GIVE_LOADOUT_TO_PED

```c
// 0xCAC8B3FE410DB19E
Any GIVE_LOADOUT_TO_PED(Ped p0, Hash loadout, Hash reason, Any cancelToken, int typeHandle);
```

## Parameters
* **p0**:
* **loadout**:
* **reason**:
* **cancelToken**:
* **typeHandle**:

## Return value

## Research
```json
{
 "rva": "0x04A87E00",
 "calls": 44,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "CPed + loadout hash (loadout_default, lo_ag_tss_*) + add reason Hash(\"LoadOut\"), cancellation token, awaited task; reaches _GIVE_WEAPON_COLLECTION_TO_PED and inventory transfer; GTA V name",
 "estimate": "WEAPON::GIVE_LOADOUT_TO_PED",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: GTA V name, sorts between GET_WEAPONTYPE_GROUP and _GIVE_WEAPON_COLLECTION_TO_PED, untaken; CPed, two hashes (literal \"LoadOut\"/loadout_default and loadout ids like 0x066532DD), cancellation token, caller line -> returns a Task (async give through 144aa9650)"
}
```
