---
ns: CLOCK
confidence: rage.tools exe-behaviour-medium
---
## _SUBTRACT_SECONDS_FROM_SECONDS_SINCE_BASE_YEAR

```c
// 0x14C14198DE653C4E
void _SUBTRACT_SECONDS_FROM_SECONDS_SINCE_BASE_YEAR(Any* p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD9610",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(int* seconds, int n): 0x143cdbde0 is *p -= n; the 2-cell sibling of the 7-cell _SUBTRACT_FROM_SECONDS_SINCE_BASE_YEAR just before it (as 0x61BC follows _ADD_TO_SECONDS_SINCE_BASE_YEAR); sorts before _TRANSLATE_"
}
```
