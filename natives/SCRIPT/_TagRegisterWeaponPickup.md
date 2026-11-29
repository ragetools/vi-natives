---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _TAG_REGISTER_WEAPON_PICKUP

```c
// 0xB9CEA79AAB8FE916
BOOL _TAG_REGISTER_WEAPON_PICKUP(unsigned int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044681C0",
 "calls": 9,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, entity) -> bool: 1444706d0 -> 142a0ebe0: MOV [RSP+0x20],0x4BD3E199 (joaat \"weaponpickup\") then 142a0e070, the shared register of _TAG_REGISTER_PED/PROP/ITEM; between shipped _TAG_REGISTER_VEHICLE and _TAG_RELEASE_GROUP"
}
```
