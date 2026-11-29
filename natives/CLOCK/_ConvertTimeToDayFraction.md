---
ns: CLOCK
confidence: rage.tools exe-behaviour-medium
---
## _CONVERT_TIME_TO_DAY_FRACTION

```c
// 0xE0770B51E335258D
float _CONVERT_TIME_TO_DAY_FRACTION(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CCF8C0",
 "calls": 37,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(hours, minutes, seconds) -> float: FUN_143ce9b40 validates the time (FUN_144ebb7c0), computes (h + m/60 + s/3600)/24 and passes it through FUN_144ebb9a0, a piecewise remap to quarters 0/0.25/0.5/0.75 at three breakpoints (DAT_148617fc4..fcc); fed GET_CLOCK_HOURS/MINUTES/SECONDS and literals 6/17/23; inverse of 0x5504"
}
```
