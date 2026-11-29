---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _MAKE_PED_DROP_ALL_WEAPONS

```c
// 0x1ACCEB7BC3D619F5
void _MAKE_PED_DROP_ALL_WEAPONS(Entity p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A8BBB0",
 "calls": 18,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped,bool,bool): 144aa64f0 -> 142556890(ped,!b2,b2,flags b1<<4|8), the same flag byte MAKE_PED_DROP_WEAPON's core 144aa6320 builds; scripts call it when a ped surrenders while holding a gun or melee weapon; 'ALL' rests on no single-weapon argument"
}
```
