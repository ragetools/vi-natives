---
ns: ITEMDATABASE
aliases: ["_GET_MODEL_PART_INFO"]
confidence: rage.tools estimate low
---
## _GET_MODEL_PART_OFFSET

```c
// 0xC2CD1FDE5F355294
Any _GET_MODEL_PART_OFFSET(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value
Returns 3 cells.

## Research
```json
{
 "rva": "0x04A846C0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 3,
 "estimate": "ITEMDATABASE::_GET_MODEL_PART_OFFSET",
 "estimate_confidence": "low",
 "estimate_evidence": "(key, index) -> 3-cell struct through 1424e88a0 (1414890f0 init, 1424e8790 sorted 0x70-stride table at 14763b978); callers pair it with ITEMDATABASE fill-out calls; noun guessed."
}
```
