---
ns: WEAPON
aliases: ["_GET_PED_INFINITE_AMMO_CLIP"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_PED_UNLIMITED_AMMO_CLIP

```c
// 0xA4B340BDB0255DE6
BOOL _GET_PED_UNLIMITED_AMMO_CLIP(Ped p0);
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
 "evidence": "ped inventory byte +0x44E / ped component +0x15D5 bit 3, both set by SET_PED_INFINITE_AMMO_CLIP; scripts treat true as unlimited ammo (-2). INFINITE sorts before the order-checked GET_PED_LAST_WEAPON_IMPACT_COORD, hence UNLIMITED; ALL_WEAPONS < CLIP kept"
}
```
