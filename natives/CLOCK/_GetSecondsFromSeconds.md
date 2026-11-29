---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _GET_SECONDS_FROM_SECONDS

```c
// 0xC47DF8E8CE79AF1C
int _GET_SECONDS_FROM_SECONDS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD31C0",
 "calls": 26,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(seconds) -> int: FUN_143ce1950 fills the date-time struct with FUN_1451acfb0 and returns +0x18, the seconds within the minute (param % 60); the X_FROM_SECONDS family (DAY_OF_MONTH, HOURS, MINUTES, MONTH) completes with SECONDS, which sorts just before the next handler _GET_SECONDS_SINCE_BASE_YEAR"
}
```
