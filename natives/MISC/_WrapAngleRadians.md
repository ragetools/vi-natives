---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _WRAP_ANGLE_RADIANS

```c
// 0x90F8BA5B0E2D4FCE
float _WRAP_ANGLE_RADIANS(float p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04D01F40",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "144d03bd0: s = x>=0 ? pi : -pi; r = fmodf(x+s, 2pi) - s; r<=-pi -> pi: angle wrapped into (-pi, pi]; script wraps accumulated angles with it"
}
```
