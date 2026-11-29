---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_PROJECTILE_OWNED_BY_PED

```c
// 0x45C31B9F8782A497
Entity _GET_PROJECTILE_OWNED_BY_PED(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A857D0",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 2,
 "estimate": "WEAPON::_GET_PROJECTILE_OWNED_BY_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped) -> entity: 142568890 scans pool DAT_1499aaf70 (records with entity +0x8, owner entity id +0x2c, +0x224 == current id) for an entry owned by the ped and returns its CObject; scripts check it with 0xE72C (DOES_*_EXIST on CObject 0x9CEC50B6), set its LOD distance, scale its velocity and wait for it near a target (1D42)"
}
```
