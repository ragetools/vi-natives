---
ns: WEAPON
confidence: rage.tools estimate medium
---
## EXPLODE_PROJECTILES

```c
// 0x2A22DD533106013E
void EXPLODE_PROJECTILES(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A81580",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "WEAPON::EXPLODE_PROJECTILES",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (ped, weaponHash) void: 144ab5f80 looks the weapon up (140081790), takes its ammo info (+0x28 -> +0x110 first entry), and when the ammo kind is 3 and the info passes class check 0xE58DB361 calls 1425686a0(ped, ammo id): detonate that ped's projectiles of the weapon; GTA V EXPLODE_PROJECTILES(ped, weaponHash, instant) sorts just before EXPLODE_VEHICLE; GTA VI drops the bool"
}
```
