---
ns: NETWORK
confidence: rage.tools exe-behaviour-medium
---
## _NETWORK_SPAWN_CONFIG_SET_HEADING_FACE_ENTITY

```c
// 0x110CC45544E1373D
void _NETWORK_SPAWN_CONFIG_SET_HEADING_FACE_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C158A0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(entity) -> generic target at config +0x28160 set to the entity (145224ba0) and +0x281a0 = -1.0; 0x9949 sets the same target to coords and 0x0434 to a fixed value, so a facing target (inference); sorts after SET_GROUND_TO_ROOT_OFFSET"
}
```
