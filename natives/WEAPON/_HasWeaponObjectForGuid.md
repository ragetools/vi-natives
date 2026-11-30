---
ns: WEAPON
confidence: rage.tools exe-ghidra-consensus
---
## _HAS_WEAPON_OBJECT_FOR_GUID

```c
// 0xB242861C8F623782
BOOL _HAS_WEAPON_OBJECT_FOR_GUID(Ped p0, Any weaponGuid);
```

## Parameters
* **p0**:
* **weaponGuid**:

## Return value

## Research
```json
{
 "rva": "0x04A88530",
 "calls": 13,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "CPed weapon component 1450ab0d0, item found by GUID, weapon info +0x60/+0x68 entry checked by 1452206a0; callers pass a GUID from GET_PED_WEAPON_GUID_AT_ATTACH_POINT | blind second reading: _HAS_WEAPON_GUID_ON_PED"
}
```
