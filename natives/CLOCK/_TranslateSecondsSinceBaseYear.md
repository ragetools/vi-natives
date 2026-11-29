---
ns: CLOCK
confidence: rage.tools exe-behaviour-medium
---
## _TRANSLATE_SECONDS_SINCE_BASE_YEAR

```c
// 0xB0C7B08B39252AA9
void _TRANSLATE_SECONDS_SINCE_BASE_YEAR(int p0, Any* p1, Any* p2, Any* p3, Entity p4, Any* p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x03CD96C0",
 "calls": 15,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "(int t, &s, &m, &h, &a, &b, &y): FUN_1413d9cb0 splits t (0x1451acfb0) and writes seconds, minutes, hours, day-1, month, year-1970; reverse of the B973/0x7C60 setters; name word chosen to keep this camera/clock run ascending (after F4BD, before 2C3F)"
}
```
