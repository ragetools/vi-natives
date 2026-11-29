---
ns: CLOCK
confidence: rage.tools exe-behaviour-medium
---
## _CONVERT_DAY_FRACTION_TO_TIME

```c
// 0x55043C6DE50EE2DD
void _CONVERT_DAY_FRACTION_TO_TIME(float p0, Any* p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03CCF860",
 "calls": 45,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(float, &hours, &minutes, &seconds): FUN_143cde680 gets f = FUN_14337c4d0(x) and writes h = f*24, m = f*1440 - 60h, s = f*86400 - 3600h - 60m; literals 0.25/0.75/0.58 are day fractions; co-used with SET_CLOCK_TIME; pairs with 0xE077; sorts after CONDITION_* before COUNT_PEDS"
}
```
