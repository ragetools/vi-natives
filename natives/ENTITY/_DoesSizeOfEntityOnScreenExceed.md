---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _DOES_SIZE_OF_ENTITY_ON_SCREEN_EXCEED

```c
// 0x918BC0E7BB2C0EA6
BOOL _DOES_SIZE_OF_ENTITY_ON_SCREEN_EXCEED(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C078D0",
 "calls": 12,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, float) -> 143c34de0: 1436aa660 projects the entity with the camera FOV/aspect into two screen extents; true if either >= threshold (0.1 typical). Called with IS_ENTITY_OCCLUDED and _REQUEST_ENTITY_VISIBILITY_TRACKING. DOES_SCREEN_* would sort before DOES_SHOCKING_EVENT_EXIST"
}
```
