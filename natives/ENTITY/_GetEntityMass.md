---
ns: ENTITY
confidence: rage.tools exe-behaviour
---
## _GET_ENTITY_MASS

```c
// 0xA558E927B96DD88C
float _GET_ENTITY_MASS(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0A370",
 "calls": 24,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "(entity) -> 143c2fe30: physics component 1450bb780 -> 144dd13d0 body float +0x4c; scripts pass it as the mass argument of SET_OBJECT_PHYSICS_PARAMS. Sorts in GET_ENTITY_LOD_DIST..GET_ENTITY_MAX_HEALTH"
}
```
