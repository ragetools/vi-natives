---
ns: CLOCK
confidence: rage.tools exe-behaviour
---
## _SUBTRACT_FROM_SECONDS_SINCE_BASE_YEAR

```c
// 0xE464B64A5E486E31
void _SUBTRACT_FROM_SECONDS_SINCE_BASE_YEAR(Any* p0, int p1, int p2, int p3, int p4, int p5, int p6);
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
 "rva": "0x03CD95A0",
 "calls": 13,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "FUN_145dad050(int* t, s, m, h, d, mo, y): splits *t (0x1451acfb0), adds -h,-m,-s (0x1451ad0e0), -d (0x1451ad110), -mo (0x1402eb960), -y (0x1402eb9c0), writes back with base 1970: exact negation of shipped _ADD_TO_SECONDS_SINCE_BASE_YEAR (same 7 cells); SUBTRACT_ sorts after STOP_SCRIPT_GLOBAL_SHAKING in this camera/clock run"
}
```
