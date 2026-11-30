---
ns: ENTITY
aliases: ["_GET_DIRECTION_FROM_PED_TO_ENTITY"]
confidence: rage.tools estimate low
---
## _GET_DIMENSION_OF_ENTITY_ON_SCREEN

```c
// 0xC2C6F549CEA56D14
float _GET_DIMENSION_OF_ENTITY_ON_SCREEN(Entity p0, Entity p1, Vector3 p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04A82D00",
 "calls": 3,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "ENTITY::_GET_DIMENSION_OF_ENTITY_ON_SCREEN",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves a ped and an entity (or uses coords when non-zero), checks whether the ped holds weapon 0xD17E2826, then a vector difference and dot-style float. gamemodes keeps the entity with the largest value for the player."
}
```
