---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_ITEM_SALE_INFO"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SHOP_MODIFIER_INFO

```c
// 0xF84A314BE7F31CCE
BOOL _ITEMDATABASE_GET_ITEM_SHOP_MODIFIER_INFO(int p0, Any* p1, int p2);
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
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SHOP_MODIFIER_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks up the price-modifier record (141b604c0, as 0xD60F) and fills struct 0x82220508 (hash + two lists); scripts call it for each modifier that 0xD60F accepts, filling the output array."
}
```
