---
ns: PED
aliases: ["_SET_WEAPON_GROUP_DAMAGE_BLOCKED_FOR_PED"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_BLOCK_DAMAGE_FROM_WEAPON_GROUP

```c
// 0x5A3D1D7221172CF5
void _SET_BLOCK_DAMAGE_FROM_WEAPON_GROUP(Ped p0, Hash weaponGroup, BOOL toggle);
```

## Parameters
* **p0**:
* **weaponGroup**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BDBD90",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "FUN_144bdf050 finds or inserts the hash in the sorted 16-byte list of the ped damage-modifier record and sets bit 0 of the entry's flags. Scripts pass group_launcher with 1 during a defensive fight and 0 at cleanup. | third blind reading agrees: _SET_DAMAGE_FLAG_FOR_WEAPON_GROUP"
}
```
