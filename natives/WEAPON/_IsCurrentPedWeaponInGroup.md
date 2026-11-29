---
ns: WEAPON
confidence: rage.tools exe-behaviour-medium
---
## _IS_CURRENT_PED_WEAPON_IN_GROUP

```c
// 0xC981A23D29869D65
BOOL _IS_CURRENT_PED_WEAPON_IN_GROUP(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A88B90",
 "calls": 53,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "CPed, group hash -> 144edcc30(ped, 0) current weapon info, compares info+0x2c with the hash; literals joaat group_pistol, group_rifle, group_sniper, group_unarmed"
}
```
