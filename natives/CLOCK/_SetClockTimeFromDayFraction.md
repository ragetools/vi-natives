---
ns: CLOCK
confidence: rage.tools exe-behaviour-medium
---
## _SET_CLOCK_TIME_FROM_DAY_FRACTION

```c
// 0xB8D92EFD5703A770
void _SET_CLOCK_TIME_FROM_DAY_FRACTION(float p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD6940",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "float f, bool: FUN_143cde680 makes h = f*24, m, s; bool true -> 0x143cde6e0, which moves the date on a day when the new time is earlier (as ADVANCE_CLOCK_TIME_TO), false -> 0x143cde5e0 (set); scripts pass 0.26 / 0.74 / 0; SET_CLOCK_TIME_* sorts before SET_CLOCK_TIME"
}
```
