---
ns: PED
aliases: ["_ALLOW_PED_AMBIENT_REACTIONS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _ALLOW_PED_UNDERWATER_WEAPON_USE

```c
// 0x6442E99B24BDFAB4
void _ALLOW_PED_UNDERWATER_WEAPON_USE(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A7E890",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Ped+bool; set to 1 right after giving a speargun loadout, reset to 0 in cleanup states. | third blind reading agrees: _ALLOW_PED_WEAPON_USE_UNDERWATER"
}
```
