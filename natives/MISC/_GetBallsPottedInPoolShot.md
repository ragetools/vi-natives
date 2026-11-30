---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_BALLS_POTTED_IN_POOL_SHOT

```c
// 0x8456A4A63BF91AF7
Hash _GET_BALLS_POTTED_IN_POOL_SHOT(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E84DA0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_BALLS_POTTED_IN_POOL_SHOT",
 "estimate_confidence": "low",
 "estimate_evidence": "(table, shot, &array): count from the pool shot record (143900ce0) and fills an int array of ball indices; script checks whether arr[0] is the black ball."
}
```
