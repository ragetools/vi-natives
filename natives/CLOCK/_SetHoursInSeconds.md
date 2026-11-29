---
ns: CLOCK
confidence: rage.tools exe-behaviour-medium
---
## _SET_HOURS_IN_SECONDS

```c
// 0xCE7502732F028AF2
void _SET_HOURS_IN_SECONDS(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD7640",
 "calls": 16,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(int* seconds, hours): splits *seconds into a date-time (FUN_1451acfb0), replaces the hour keeping minutes and seconds (FUN_144ebb720), writes back seconds since 1970 (FUN_145351dc0 base 0x7b2); inverse of _GET_HOURS_FROM_SECONDS; the low _SET_LOCATION_* names at 0x3cd75a0/75f0/7690 around it cannot all hold"
}
```
