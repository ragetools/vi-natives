---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _LAUNCH_ENTITY_TOWARDS_COORD

```c
// 0x0F04157E0D2A0329
float _LAUNCH_ENTITY_TOWARDS_COORD(Entity p0, Vector3 p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0F450",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(entity, Vector3 target, float angle deg) -> float: FUN_143c2b040 resolves the entity (1407ba630), takes its position (+0x70), clamps the angle to +-89 deg (0x42b20000), solves the ballistic speed with g = 9.8, builds the launch velocity and applies it through 143c2b200(entity, 1, vel, 0, 1, 0); returns the speed or -1; one call: (entity, pos+offset, 45.0) once per object; verb guessed, sorts afte"
}
```
