---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _HAS_ENTITY_BEEN_DAMAGED_BY_ENTITY_WITH_DAMAGE_TYPE

```c
// 0x887F389DDD2CD743
BOOL _HAS_ENTITY_BEEN_DAMAGED_BY_ENTITY_WITH_DAMAGE_TYPE(Entity p0, Entity p1, int p2, int p3, BOOL p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03C0D110",
 "calls": 252,
 "arg_cells": 8,
 "return_cells": 1,
 "evidence": "same body as HAS_ENTITY_BEEN_DAMAGED_BY_ENTITY (victim damage list, vehicle-driver and mount fallbacks) but FUN_14130c980 also matches weapon-info damage type (+0x1c) == p2 and record age <= p3 ms; scripts pass 7/8/4/17 with 0..5000; sorts just before HAS_ENTITY_BEEN_DAMAGED_BY_ENTITY ('_' below end)"
}
```
