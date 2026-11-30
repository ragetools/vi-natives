---
ns: WEAPON
confidence: rage.tools exe-ghidra-official
---
## EXPLODE_PROJECTILES

```c
// 0x2A22DD533106013E
void EXPLODE_PROJECTILES(Ped p0, Hash weaponHash);
```

## Parameters
* **p0**:
* **weaponHash**:

## Research
```json
{
 "rva": "0x04A81580",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Looks up the weapon info by hash, needs ammo kind 3 (projectile) of class 0xE58DB361, then walks the projectile pool with a filter on the owner ped and detonates each; scripts call it with a ped and a weapon hash after _TASK_USE_WEAPON.",
 "estimate": "WEAPON::EXPLODE_PROJECTILES",
 "estimate_confidence": "medium",
 "estimate_evidence": "list-signature: (ped, weaponHash) void: 144ab5f80 looks the weapon up (140081790), takes its ammo info (+0x28 -> +0x110 first entry), and when the ammo kind is 3 and the info passes class check 0xE58DB361 calls 1425686a0(ped, ammo id): detonate that ped's projectiles of the weapon; GTA V EXPLODE_PROJECTILES(ped, weaponHash, instant) sorts just before EXPLODE_VEHICLE; GTA VI drops the bool"
}
```
