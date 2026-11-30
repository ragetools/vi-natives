---
ns: WEAPON
confidence: rage.tools exe-ghidra-consensus
---
## _GET_AMMO_TYPES_FOR_PED_WEAPON

```c
// 0x71442C4A7E303719
Any _GET_AMMO_TYPES_FOR_PED_WEAPON(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A81D50",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Resolves the ped's inventory component (1450ab0d0), walks its weapons (helpers shared with HAS_PED_GOT_WEAPON/_GET_CARRIED_WEAPONS) and builds a de-duplicated hash array; scripts foreach the returned hashes as ammo types. | blind second reading: _GET_AMMO_TYPES_FOR_PED"
}
```
