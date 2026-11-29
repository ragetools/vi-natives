---
ns: CLOCK
confidence: rage.tools exe-behaviour-medium
---
## _GET_HOURS_FROM_SECONDS

```c
// 0xBF3452B158BC08F6
int _GET_HOURS_FROM_SECONDS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD21B0",
 "calls": 159,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_14208dc40 builds a date-time from seconds (FUN_1451acfb0 splits /86400 /3600 /60; base year 1970 in sibling 484E) and returns the time-of-day hour field (+0x10, kept mod 24 by FUN_144e8fe90); scripts feed _GET_SECONDS_SINCE_BASE_YEAR and compute h*3600 + 0x07AE(x)*60 + 0xC47D(x) and pass it as SET_CLOCK_TIME hour; siblings 0x07AE (just after GET_MILLISECONDS_PER_GAME_MINUTE) and 0xC47D sort as"
}
```
