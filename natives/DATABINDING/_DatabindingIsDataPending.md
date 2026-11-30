---
ns: DATABINDING
aliases: ["DATABINDING_HAS_ENTITY"]
confidence: rage.tools estimate low
---
## _DATABINDING_IS_DATA_PENDING

```c
// 0xFA1DBFBD03C82A74
BOOL _DATABINDING_IS_DATA_PENDING(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044CCD60",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "DATABINDING::_DATABINDING_IS_DATA_PENDING",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash path struct) -> bool: 1444d0f90 wraps the path (142318f60) and, when manager DAT_149e249a0 exists, returns state 142319000 < 2 (same state the async 0x60C8 reads); scripts pass {progress, collectables_card, hash, index} and return the result as a flag."
}
```
