---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SALE_INFO

```c
// 0xF84A314BE7F31CCE
BOOL _ITEMDATABASE_GET_ITEM_SALE_INFO(int p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8DAE0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SALE_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, &struct, 0) via 143e9bc80 (141b604c0 as in 0xD60F, table 0x14abc4288) filling a struct of type 0x82220508; sorts after _ITEMDATABASE_GET_ITEM_PRICE_MODIFIERS"
}
```
