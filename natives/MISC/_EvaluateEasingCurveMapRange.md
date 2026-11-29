---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _EVALUATE_EASING_CURVE_MAP_RANGE

```c
// 0x4957A61D1C70F2DF
float _EVALUATE_EASING_CURVE_MAP_RANGE(int p0, float p1, float p2, float p3, float p4, float p5);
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
 "rva": "0x03CD0430",
 "calls": 4,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(curve, x, inMin, inMax, outMin, outMax) -> float: 145210d50 normalises (x-inMin)/(inMax-inMin) with clamping, eases it with FUN_145210e10 and lerps outMin..outMax; follows _LERP and precedes _EVALUATE_EASING_CURVE"
}
```
