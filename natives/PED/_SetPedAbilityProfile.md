---
ns: PED
aliases: ["_SET_PED_ACTIVE_PLAYER_TYPE"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_ABILITY_PROFILE

```c
// 0x378F4D204D7A52F1
void _SET_PED_ABILITY_PROFILE(Ped p0, Hash profile);
```

## Parameters
* **p0**:
* **profile**:

## Research
```json
{
 "rva": "0x04BD7860",
 "calls": 78,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped,hash): FUN_144be25f0 looks the hash up in registry 0x14a9e8908 under lock and applies the record to component FUN_144f3aef0 via FUN_143c8c480; scripts pass the same hash they give _ADD_ENTITY_TAG. Third-party name _SET_PED_ACTIVE_PLAYER_TYPE sorts after SET_PED_ACCURACY. | blind second reading: _SET_PED_ABILITY_PROFILE"
}
```
