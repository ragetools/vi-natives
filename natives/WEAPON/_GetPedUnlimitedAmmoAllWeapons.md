---
ns: WEAPON
aliases: ["_GET_PED_INFINITE_AMMO_ALL_WEAPONS"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_PED_UNLIMITED_AMMO_ALL_WEAPONS

```c
// 0xBA8D5AFA8221D032
BOOL _GET_PED_UNLIMITED_AMMO_ALL_WEAPONS(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A851E0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "decodes the obfuscated flag at inventory +0x190+0x2BC that _SET_PED_INFINITE_AMMO_ALL_WEAPONS writes; scripts clear it with that setter. INFINITE sorts before the order-checked GET_PED_LAST_WEAPON_IMPACT_COORD (layout; it shares this decoder, so may itself be misnamed), hence UNLIMITED"
}
```
