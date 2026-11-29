---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _SET_DAY_OF_MONTH_IN_SECONDS

```c
// 0xC3A458699A45079D
void _SET_DAY_OF_MONTH_IN_SECONDS(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD6B60",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(int* seconds, day) -> void: 145dad380 splits *t (1451acfb0), 1451acd40(dt, day, month +8, year +0xC) replaces the day keeping month and year, writes back seconds since 1970 (145351dc0); sibling of _SET_HOURS_IN_SECONDS; sorts before _SET_DOOR_FLAG"
}
```
