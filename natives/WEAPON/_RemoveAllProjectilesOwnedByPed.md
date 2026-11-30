---
ns: WEAPON
confidence: rage.tools exe-ghidra-medium
---
## _REMOVE_ALL_PROJECTILES_OWNED_BY_PED

```c
// 0x3D5E3D9C92683648
void _REMOVE_ALL_PROJECTILES_OWNED_BY_PED(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E8EF00",
 "calls": 31,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "resolves the ped, walks the projectile pool 0x1499aaf70 (141885dd0, shared with REMOVE_ALL_PROJECTILES_OF_TYPE) with an owner==ped filter and destroys matches; scripts call it on the player beside REMOVE_ALL_PROJECTILES_OF_TYPE",
 "estimate": "WEAPON::_REMOVE_ALL_PROJECTILES_OWNED_BY_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> void: 141885dd0 visits the projectile manager 0x1499aaf70; for each projectile whose owner (1407b28d0, +0x2c) is the ped, 142568480 takes entity +0x16c and calls 1450e1330(entity, 0x33); that 0x33 means removal is unverified"
}
```
