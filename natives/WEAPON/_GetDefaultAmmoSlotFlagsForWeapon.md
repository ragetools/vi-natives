---
ns: WEAPON
aliases: ["GET_DEFAULT_WEAPON_MAGAZINE_SIZE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_DEFAULT_AMMO_SLOT_FLAGS_FOR_WEAPON

```c
// 0x040A2DCCD0A3E2E6
int _GET_DEFAULT_AMMO_SLOT_FLAGS_FOR_WEAPON(int weapon_key, Any slot);
```

## Parameters
* **weapon_key**:
* **slot**:

## Return value

## Research
```json
{
 "rva": "0x04A82BC0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Weapon info reached via max-ammo-in-clip-by-guid helpers; returns a flag int; caller tests bit 0 for specific weapon hashes. Exact noun a guess. | third blind reading agrees: _GET_DEFAULT_AMMO_FLAGS_FOR_WEAPON_GUID"
}
```
