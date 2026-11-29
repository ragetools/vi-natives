---
ns: OBJECT
aliases: ["_SET_OBJECT_BREAK_SCALE"]
confidence: rage.tools estimate low
---
## _SET_OBJECT_FRAGMENT_DAMAGE_HEALTH

```c
// 0xE809A77600466002
void _SET_OBJECT_FRAGMENT_DAMAGE_HEALTH(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C172B0",
 "calls": 23,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "OBJECT::_SET_OBJECT_FRAGMENT_DAMAGE_HEALTH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object -> fragment instance 144e258f0 +0x1d4 = float; callers pass 100.0, 10.0, 1.0, 0.85 beside SET_ENTITY_HEALTH on pinned map entities; between SET_OBJECT_FORCE_VEHICLES_TO_AVOID and _SET_OBJECT_KICKABLE; the pairing with GET_OBJECT_FRAGMENT_DAMAGE_HEALTH is not verified"
}
```
