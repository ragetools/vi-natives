---
ns: PED
aliases: ["_CLEAR_PED_PERSISTENT_DAMAGE_BY_ZONE"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_PED_OVERLAY_DAMAGE_BY_ZONE

```c
// 0x778EAF02CB3EEEEB
void _CLEAR_PED_OVERLAY_DAMAGE_BY_ZONE(Ped p0, int zone);
```

## Parameters
* **p0**:
* **zone**:

## Research
```json
{
 "rva": "0x04BC82E0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, zone): damage component -> the decal clear CLEAR_PED_DAMAGE_DECAL_BY_ZONE uses, with 'ALL' 0x45835226, -1.0 and type mask 4; called with zone 17 next to 0xFDF5 (mask 1) | blind second reading: _CLEAR_PED_OVERLAY_DECALS_BY_ZONE"
}
```
