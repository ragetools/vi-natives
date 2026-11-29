---
ns: CLOCK
confidence: rage.tools exe-behaviour-medium
---
## _GET_DIFFERENCE_BETWEEN_TIMESTAMPS

```c
// 0x96963E57B68D659A
void _GET_DIFFERENCE_BETWEEN_TIMESTAMPS(int p0, int p1, Any* p2, Any* p3, Any* p4, Any* p5, Any* p6, Any* p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x03CD1760",
 "calls": 5,
 "arg_cells": 8,
 "return_cells": 0,
 "evidence": "(t1, t2, six outputs): FUN_1413d9c70 = |t1 - t2| split by 1413d9cb0 into six parts (scripts use d*24+h), where _GET_DIFFERENCE_BETWEEN_TIMES splits into five fixed units; called with _GET_SECONDS_SINCE_BASE_YEAR results; TIMES < TIMESTAMPS keeps the order"
}
```
