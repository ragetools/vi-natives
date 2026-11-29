---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _IS_ENTITY_INSIDE_SCRIPT_AREA

```c
// 0xAEB48D53CC973E22
BOOL _IS_ENTITY_INSIDE_SCRIPT_AREA(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0E100",
 "calls": 1089,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(Entity, area id, int mode) -> bool: area from hashed table FUN_144f1f810(id), FUN_141beebd0 mode filter for peds (1 = on foot, 2 = in vehicle), then the area shape's virtual containment test on the entity position; ids come from 0x2C024B66 (scripthook: GET_SCRIPT_AREA_BY_NAME); the only list name in IN_WATER..OCCLUDED is IS_ENTITY_IN_ZONE, which takes a string (3 cells), and \"IN_SCRIPT_AREA\" woul"
}
```
