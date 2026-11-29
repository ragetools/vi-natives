---
ns: WEAPON
confidence: rage.tools estimate low
---
## _DISCHARGE_PED_WEAPON

```c
// 0xFA8A33A686CE9E58
BOOL _DISCHARGE_PED_WEAPON(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A80B70",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "WEAPON::_DISCHARGE_PED_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> bool: needs ped component 3 (1450e1520), then 1425571c0(ped, 0, 0, 0) with no weapon given uses the equipped one (component +0x88 -> weapon object 14523f870), checks weapon info flags +0x348/+0x34c and clip ammo (+0x338 index into +0x328, +0xc > 0), allocates from pool DAT_14ab56668 and runs 142c76c70; the only caller ignores the result; between 0x91C88489A4B3C205 (ped wea"
}
```
