---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _IS_ENTITY_IN_BOUNDS_OF_SCRIPT_AREA

```c
// 0x07A22330A969A4B0
BOOL _IS_ENTITY_IN_BOUNDS_OF_SCRIPT_AREA(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0DFD0",
 "calls": 5,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(entity, script area id, int) -> bool: 143c2c460 resolves the entity and the area (144f1f810), checks 141beebd0(entity, int), takes the entity bounds (1403501b0) and tests them against the area shape +0x18 and its +0x90..+0xa0 box; smugglerdeliverymission; sorts after IS_ENTITY_IN_AREA, before 0xB7CA and IS_ENTITY_IN_WATER"
}
```
