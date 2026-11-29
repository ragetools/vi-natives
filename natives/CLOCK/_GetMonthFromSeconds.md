---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _GET_MONTH_FROM_SECONDS

```c
// 0x352E720374F7BCBC
int _GET_MONTH_FROM_SECONDS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD25A0",
 "calls": 22,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(seconds) -> int: FUN_143ce1e40 fills the date-time struct with FUN_1451acfb0 and returns +8, the month (FUN_1451ace30 indexes its month table with it); co-used with SET_CLOCK_DATE/GET_CLOCK_MONTH; after MINUTES in handler order and name order"
}
```
