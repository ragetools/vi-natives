---
ns: WEAPON
aliases: ["_GET_CURRENT_PED_WEAPON_AMMO_TYPE"]
confidence: rage.tools estimate low
---
## _GET_CURRENT_AMMO_TYPE_OF_PED_WEAPON_OBJECT

```c
// 0xCAA011EC8184E65B
unsigned int _GET_CURRENT_AMMO_TYPE_OF_PED_WEAPON_OBJECT(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A82650",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_CURRENT_AMMO_TYPE_OF_PED_WEAPON_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, object) -> int: needs the ped's inventory component 1450ab0d0 and the object's weapon component 144eaa5a0 (CObject via 14133bbd0), then 1450ab140(component, -1, 0) and returns its +0x20; bankheistfinale; bracket _GET_CURRENT_AMMO_TYPE_FROM_GUID..0x6353"
}
```
