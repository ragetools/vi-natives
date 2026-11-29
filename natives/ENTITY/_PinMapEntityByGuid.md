---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _PIN_MAP_ENTITY_BY_GUID

```c
// 0x3980B5AE465105CB
int _PIN_MAP_ENTITY_BY_GUID(Entity p0, Vector3 p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0FAE0",
 "calls": 86,
 "arg_cells": 5,
 "return_cells": 1,
 "evidence": "(map entity Guid, Vector3, flags) -> int: 1429ea310 builds a pin request from the Guid and position, 1419f4530 on the map-entity manager 140a54d90 returns its id; results go to IS_MAP_ENTITY_PINNED / _GET_PINNED_MAP_ENTITY; flags 13/15/5 match PIN_CLOSEST_MAP_ENTITY; sorts PIN_CLOSEST_MAP_ENTITY < PIN_MAP_ENTITY_* < PIN_MAP_ENTITY"
}
```
