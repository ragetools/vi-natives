---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_COLLIDING_ENTITY

```c
// 0xB3F771DE11164B26
BOOL _GET_ENTITY_COLLIDING_ENTITY(Entity p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C09C30",
 "calls": 23,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(entity, &entity, &value) -> 142085090: walks the entity's contact records (144ee9d60/1451f54f0, id +0x664) and returns the first other entity plus +0x20->+0x60 of it. Called right after HAS_ENTITY_COLLIDED_WITH_ANYTHING; \"COLLIDING\" < \"COLLISION_DISABLED\""
}
```
