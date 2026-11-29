---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _RELOAD_PED_WEAPON_BY_GUID

```c
// 0xBAC7810A17F0FD26
BOOL _RELOAD_PED_WEAPON_BY_GUID(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8CD00",
 "calls": 35,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(ped,&guid)->bool: 144aa3f60(ped,guid,25000): finds the GUID weapon (1410ff7b0), takes ammo of its type from the inventory capped at 25000 and writes the clip (140dfa360), returns success; callers pair it with GET_PED_WEAPON_GUID_AT_ATTACH_POINT/SET_PED_AMMO_BY_TYPE; sorts (RELEASE_LOCK_VOLUME,REMOVE_ALL_PED_AMMO)"
}
```
