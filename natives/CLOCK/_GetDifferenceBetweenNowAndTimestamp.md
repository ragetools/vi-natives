---
ns: CLOCK
confidence: rage.tools exe-behaviour-medium
---
## _GET_DIFFERENCE_BETWEEN_NOW_AND_TIMESTAMP

```c
// 0xB900CCD4D815908B
void _GET_DIFFERENCE_BETWEEN_NOW_AND_TIMESTAMP(int p0, Any* p1, Any* p2, Any* p3, Entity p4, Any* p5);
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
 "rva": "0x03CD1680",
 "calls": 7,
 "arg_cells": 7,
 "return_cells": 0,
 "evidence": "(time, six outputs): FUN_1413d9c00 takes the current time from FUN_140762fd0 and calls the same splitter FUN_1413d9c70 as 0x9696 (|now - time| into six outputs); sorts before _GET_DIFFERENCE_BETWEEN_TIMES"
}
```
