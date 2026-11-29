---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _GET_MODEL_PART_ITEMS

```c
// 0x2A34841C4E7BC6BE
Entity _GET_MODEL_PART_ITEMS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A84790",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "ITEMDATABASE::_GET_MODEL_PART_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: int key -> 16-byte array view {pointer, count, 4} of the item def list in table DAT_14a922f50 (14073b020); callers check _ITEMDATABASE_IS_BUNDLE_VALID; noun guessed"
}
```
