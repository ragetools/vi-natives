---
ns: WEAPON
confidence: rage.tools exe-ghidra-consensus
---
## _TOGGLE_PED_WEAPON_BY_GUID

```c
// 0xD323463F4E179BC7
void _TOGGLE_PED_WEAPON_BY_GUID(Ped p0, Any* weaponGuid);
```

## Parameters
* **p0**:
* **weaponGuid**:

## Research
```json
{
 "rva": "0x04A96030",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Ped weapon component: finds the item by the GUID the script passes by reference, flips bit 0 of item +0x60 and posts the GUID to the component; scripts loop _GET_CARRIED_WEAPONS and call it when 0x78E8 reports a nonzero value. | blind second reading: _TOGGLE_PED_WEAPON_BY_GUID"
}
```
