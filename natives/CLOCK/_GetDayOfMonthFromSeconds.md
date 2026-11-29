---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _GET_DAY_OF_MONTH_FROM_SECONDS

```c
// 0x8D85DF810E9C5634
int _GET_DAY_OF_MONTH_FROM_SECONDS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD12E0",
 "calls": 28,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(seconds) -> int: FUN_14208dc70 fills a date-time struct with FUN_1451acfb0(seconds) and returns +4; the struct is {day of week +0, day +4, month +8, year +0xC, hours +0x10, minutes +0x14, seconds +0x18} (FUN_1451ace30(day, month, year) does the leap-year and /100 arithmetic on +0xC); siblings _GET_HOURS_FROM_SECONDS (+0x10), 0x07AE (+0x14), 0x352E (+8), 0xC47D (+0x18); fed _GET_SECONDS_SINCE_BASE"
}
```
