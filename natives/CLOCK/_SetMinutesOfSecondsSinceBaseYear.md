---
ns: CLOCK
confidence: rage.tools exe-behaviour-medium
---
## _SET_MINUTES_OF_SECONDS_SINCE_BASE_YEAR

```c
// 0xB973BE8AF0D5B150
void _SET_MINUTES_OF_SECONDS_SINCE_BASE_YEAR(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD77D0",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "FUN_145dad2c0(int* t, n): 0x1451acfb0 splits *t into days/h/m/s, 0x144ebb720 rebuilds time-of-day as (h, n, s, 0) i.e. replaces minutes, 0x145351dc0(...,0x7b2=1970) writes back; sibling 0x7C60 (next handler) replaces the month field the same way, so SET_MINUTES < SET_MONTH; bracket _SET_MILLISECONDS_PER_GAME_MINUTE..SET_PED_ACCURACY_PROFILE; vocabulary of shipped _ADD_TO_SECONDS_SINCE_BASE_YEAR"
}
```
