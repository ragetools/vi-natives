---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _GET_YEAR_FROM_SECONDS

```c
// 0x4EEA37250E2A1346
int _GET_YEAR_FROM_SECONDS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD3660",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "FUN_1451acfb0 splits seconds into days (/0x15180) and time, thunk_FUN_1451ad0b0 adds the days to a date {weekday +0, day +4, month +8, year +0xC; leap-year test on +0xC}; returns +0xC, the year; siblings _GET_HOURS_FROM_SECONDS (0x3cd21b0), minutes 0x07AE, seconds 0xC47D use the same split; scripts feed _GET_SECONDS_SINCE_BASE_YEAR and SET_CLOCK_DATE; Y sorts after GET_SECONDS_SINCE_BASE_YEAR"
}
```
