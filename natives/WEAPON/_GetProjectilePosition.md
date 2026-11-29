---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_PROJECTILE_POSITION

```c
// 0x1D4245553D40C914
BOOL _GET_PROJECTILE_POSITION(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A85860",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_PROJECTILE_POSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object, &vector4) -> bool: CObject (0x9CEC50B6 via 14133bbd0), world centre = transform at +0x50..+0x80 times archetype bound centre (+0x50/+0x54/+0x58); always applied to the result of 45C3 in distance checks"
}
```
