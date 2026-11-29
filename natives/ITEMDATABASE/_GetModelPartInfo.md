---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_MODEL_PART_INFO

```c
// 0xC2CD1FDE5F355294
Any _GET_MODEL_PART_INFO(Any p0, int p1);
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
 "estimate": "ITEMDATABASE::_GET_MODEL_PART_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, int index) -> 3-cell struct through 1424e88a0 (1414890f0, 1424e8790); callers pair it with ITEMDATABASE_FILLOUT_ITEM_INFO; noun guessed"
}
```
