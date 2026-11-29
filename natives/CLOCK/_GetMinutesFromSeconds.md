---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _GET_MINUTES_FROM_SECONDS

```c
// 0x07AE058BDDD392EC
int _GET_MINUTES_FROM_SECONDS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD2540",
 "calls": 46,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(seconds) -> int: FUN_145dad680 fills the date-time struct with FUN_1451acfb0 and returns +0x14 (minutes; hours +0x10 is _GET_HOURS_FROM_SECONDS); fed _GET_SECONDS_SINCE_BASE_YEAR beside ADD_TO_CLOCK_TIME/SET_CLOCK_TIME; sorts after GET_MILLISECONDS_PER_GAME_MINUTE"
}
```
