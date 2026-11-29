---
ns: ENTITY
confidence: rage.tools estimate low
---
## _GET_LAST_DAMAGE_DEALT_BY_ENTITY

```c
// 0x0B9CD4714F596CF2
float _GET_LAST_DAMAGE_DEALT_BY_ENTITY(Entity p0, Entity p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0B430",
 "calls": 15,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_LAST_DAMAGE_DEALT_BY_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (victim, attacker, &weapon) -> float via 14185a9e0: victim damage component 1451e6790, the attacker's record (14185aac0) gives the damage and writes the weapon hash; scripts test > 0 and pass the weapon to GET_WEAPONTYPE_GROUP"
}
```
