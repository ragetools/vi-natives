---
ns: CLOCK
confidence: rage.tools exe-behaviour-medium
---
## _GET_DIFFERENCE_BETWEEN_TIMES

```c
// 0xCBC750F428797FB8
void _GET_DIFFERENCE_BETWEEN_TIMES(int p0, int p1, Any* p2, Any* p3, Entity p4, Any* p5);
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
 "rva": "0x03CD16F0",
 "calls": 42,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "(a, b, &seconds, &minutes, &hours, &days, &years): FUN_143ce2c10 writes |a-b| and its totals /60, /3600, /86400, /31536000; fed _GET_SECONDS_SINCE_BASE_YEAR values; after the DAY getter, before the door getters; DIFFERENCE word chosen to fit GET_DAY..GET_DOOR"
}
```
