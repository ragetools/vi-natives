---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_BUNDLE_ITEM_ACQUIRE_COST

```c
// 0xA3D6688E35566E81
BOOL _ITEMDATABASE_GET_BUNDLE_ITEM_ACQUIRE_COST(int p0, int p1, Any* p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E8D400",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_BUNDLE_ITEM_ACQUIRE_COST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, int, &struct, int): reads the acquire-cost table DAT_14abb9aa8 (as _ITEMDATABASE_GET_ACQUIRE_COSTS_COUNT does) and fills a struct of type 0x65AD5425; sorts after _ITEMDATABASE_GET_BUNDLE_INFO"
}
```
