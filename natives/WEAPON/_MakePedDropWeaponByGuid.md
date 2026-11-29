---
ns: WEAPON
confidence: rage.tools exe-behaviour
---
## _MAKE_PED_DROP_WEAPON_BY_GUID

```c
// 0x857FC6ADF8EBF50C
Entity _MAKE_PED_DROP_WEAPON_BY_GUID(Entity p0, Any* p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04A8BC30",
 "calls": 11,
 "arg_cells": 5,
 "return_cells": 2,
 "evidence": "(ped,&guid,bool,bool)->object: same core 144aa6320 as MAKE_PED_DROP_WEAPON (which takes an attach point) but with a weapon GUID (1410ff7b0) filled by 0x9BAA..(ped,&guid,group); returns the dropped object handle (1402a6520) that scripts pass to _SET_ENTITY_CARRYING_FLAG; sorts just below MAKE_PED_DROP_WEAPON"
}
```
