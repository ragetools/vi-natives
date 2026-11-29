---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _TAG_GET_OR_ADD_WEAPON_PICKUP

```c
// 0x82C436D9CF2D9600
BOOL _TAG_GET_OR_ADD_WEAPON_PICKUP(unsigned int p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044672A0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, scope) -> bool: 144473ad0 -> 142a00e80: MOV [RSP+0x20],0x4BD3E199 (joaat \"weaponpickup\") then 1429fa0f0; directly after shipped _TAG_GET_OR_ADD_VOLUME"
}
```
