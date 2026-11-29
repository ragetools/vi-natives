---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _ADD_TO_SECONDS_SINCE_BASE_YEAR

```c
// 0x78887E27C51AC622
void _ADD_TO_SECONDS_SINCE_BASE_YEAR(Any* p0, int p1, int p2, int p3, int p4, int p5, int p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x03CCD720",
 "calls": 176,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "bracket ADD_TO_CLOCK_TIME..ADVANCE_CLOCK_TIME_TO, prefix AD, sorts inside; 0x14208e0d0(int* t, s, m, h, d, mo, y): 0x1451acfb0 splits *t into day/h/m/s, adds (h,m,s) 0x1451ad0e0, days 0x1451ad110, months 0x1402eb960, years 0x1402eb9c0, writes back 0x145351dc0(base 0x7b2=1970) into *t; calls (&t,0,0,0,2,0,0) add 2 days, (&t,0,Random(36,84),0,...) add minutes; no V/RDR name in the bracket does this"
}
```
