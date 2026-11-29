---
ns: POPULATION
confidence: rage.tools exe-behaviour-medium
---
## _ENABLE_POPULATION_SPAWN_POINT_AT_COORDS

```c
// 0x340CF0692023033A
void _ENABLE_POPULATION_SPAWN_POINT_AT_COORDS(Vector3 p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FE710",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(vec3, bool) -> FUN_14451a220: FUN_142e42520 finds the region at the coords and its nearest point (0x60-byte positions, 0x38-byte records at +0xDD8, count +0xDD4) and writes record +2 = !bool; airportheistfinale disables two fixed points with 0 and re-enables them with 1 beside 0xBEF1 (_ENABLE_AMBIENT_POPULATION_TYPE estimate) and 0x7AF7; spawn-point noun inferred from the population update FUN_14"
}
```
