---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_BALL_FIRST_HIT_IN_POOL_SHOT

```c
// 0x06453B8AE7AE3E39
int _GET_BALL_FIRST_HIT_IN_POOL_SHOT(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E84D40",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_BALL_FIRST_HIT_IN_POOL_SHOT",
 "estimate_confidence": "low",
 "estimate_evidence": "Pool-table shot record: first ball entry != -1 and its transformed world position via the table matrix (+0xbd020..), else -1; result passed to 767D with the table."
}
```
