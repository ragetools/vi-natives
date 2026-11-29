---
ns: ENTITY
confidence: rage.tools estimate low
---
## _REMOVE_OWNERSHIP_OF_ENTITY

```c
// 0x8C2E59018695AB61
int _REMOVE_OWNERSHIP_OF_ENTITY(Entity p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C11320",
 "calls": 18,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ENTITY::_REMOVE_OWNERSHIP_OF_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, int, bool) -> 0: generic entity and int to 1440b2630 when int != 0; nothing decisive read; between 4C62 and REMOVE_PARTICLE_FX_IN_RANGE"
}
```
