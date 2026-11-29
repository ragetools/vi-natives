---
ns: WEAPON
confidence: rage.tools exe-behaviour+list
---
## REMOVE_ALL_PROJECTILES_OF_TYPE

```c
// 0x2E5EA8FE0EB8929E
void REMOVE_ALL_PROJECTILES_OF_TYPE(unsigned int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8CDF0",
 "calls": 50,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(weaponHash,bool explode): 144aa5470 takes the weapon's ammo info (component isA 0xE58DB361) and calls 1425681f0 -> 141885dd0, the projectile-manager walk wave3/x09 found; scripts pass throwable hashes and 0; GTA V signature (Hash, BOOL); sorts REMOVE_ALL_PED_AMMO < it < REMOVE_VEHICLE_ASSET"
}
```
