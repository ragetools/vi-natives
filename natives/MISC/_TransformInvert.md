---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _TRANSFORM_INVERT

```c
// 0x7E150FA21ADC5E1F
Any _TRANSFORM_INVERT(Vector3 p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value
Returns 4 cells.

## Research
```json
{
 "rva": "0x04D027B0",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 4,
 "evidence": "144d03300: input (q cells0-1, p cells2-3), output (conjugate(q), -rotate(p by conjugate(q))): inverse of a quaternion+position transform"
}
```
