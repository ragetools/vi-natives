---
ns: WEAPON
confidence: rage.tools exe-behaviour
---
## _GET_PED_INFINITE_AMMO_CLIP

```c
// 0xA4B340BDB0255DE6
BOOL _GET_PED_INFINITE_AMMO_CLIP(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A85240",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> inventory 1450ab0d0 byte +0x44E (= +0x190+0x2BE, the bit SET_PED_INFINITE_AMMO_CLIP sets through 142ee5150), else ped component 144edb7b0 byte +0x15D5 bit 3 (= +0x15D4 bit 11, also set by SET_PED_INFINITE_AMMO_CLIP); sorts after _GET_PED_INFINITE_AMMO_ALL_WEAPONS, before GET_PED_WAYPOINT_PROGRESS"
}
```
