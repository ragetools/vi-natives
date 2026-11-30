---
ns: WEAPON
confidence: rage.tools exe-ghidra-medium
---
## _GET_PREFERRED_PED_WEAPON_GUID_IN_GROUP

```c
// 0x9BAAB367846C7BE1
void _GET_PREFERRED_PED_WEAPON_GUID_IN_GROUP(Ped p0, Any* outGuid, Hash group, BOOL p3);
```

## Parameters
* **p0**:
* **outGuid**:
* **group**:
* **p3**:

## Research
```json
{
 "rva": "0x04A85740",
 "calls": 9,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "ped weapon inventory (1450ab0d0 +400) searched by 14194d230 (any) or 141bd3c00 (weapon group match, shared with _GET_BEST_PED_WEAPON_IN_GROUP) and the chosen guid written out; scripts pass GET_WEAPONTYPE_GROUP and compare guids",
 "estimate": "WEAPON::_GET_PREFERRED_PED_WEAPON_GUID_IN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, &guid, group hash or 0, bool) -> 144aade80: ped weapon component 1450ab0d0, inventory +400 searched by 14194d230 (any) or 141bd3c00 (group), GUID written to the script struct; callers pass GET_WEAPONTYPE_GROUP results and 0x5C4C5883 for throwables; sorted between the PRESETS pair and 45C3"
}
```
