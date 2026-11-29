---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _GET_RANDOM_FLOAT_0_TO_1

```c
// 0xB6FFECAB2549FE11
float _GET_RANDOM_FLOAT_0_TO_1();
```

## Return value

## Research
```json
{
 "rva": "0x04D02770",
 "calls": 17,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "144d03380: multiply-with-carry state (global 14abc3ca8) = lo*0x5cdcfaa7 + hi, returns (lo & 0x7fffff) * 1.1920929e-07 in [0,1); script scales it (x*10, (1-2x)*15 degrees)"
}
```
