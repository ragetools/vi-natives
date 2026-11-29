---
ns: WEAPON
confidence: rage.tools estimate low
---
## _TOGGLE_PED_WEAPON_BY_GUID

```c
// 0xD323463F4E179BC7
void _TOGGLE_PED_WEAPON_BY_GUID(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A96030",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "WEAPON::_TOGGLE_PED_WEAPON_BY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &weapon guid) -> FUN_144a998d0: ped weapon component FUN_1404dd470, item by guid (FUN_140c59a70), flips bit 0 of item +0x60 and posts the guid to component+400 (FUN_142ee5830); guid comes from GET_PED_WEAPON_GUID_AT_ATTACH_POINT and 0x78E8893BD9BFBF72; bracket TEST_VERTICAL_PROBE..; operation word guessed"
}
```
