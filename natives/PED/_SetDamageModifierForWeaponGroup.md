---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _SET_DAMAGE_MODIFIER_FOR_WEAPON_GROUP

```c
// 0x4D29D2CF663C93A0
void _SET_DAMAGE_MODIFIER_FOR_WEAPON_GROUP(Entity p0, unsigned int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BD6040",
 "calls": 40,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(ped,hash,float): same component, sorted map +0xb8/+0xc0 keyed by weapon-group hash (literals group_thrown 0x5C4C5883, group_launcher 0x992827F7, group_pistol, group_rifle); FUN_143ba5340 multiplies attacker damage by map[weaponinfo+0x10->+0x2c]"
}
```
