---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _EVALUATE_EASING_CURVE_LERP

```c
// 0x1D77FD96640D7676
float _EVALUATE_EASING_CURVE_LERP(int p0, float p1, float p2, float p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03CD03C0",
 "calls": 9,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(curve, t, from, to) -> float: 1437424c0 evaluates the curve FUN_145210e10(curve, t), clamps to [0,1] and returns from + (to-from)*e; X_SUFFIX sorts just before _EVALUATE_EASING_CURVE"
}
```
