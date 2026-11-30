---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_ITEM_SELL_COST"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SHOP_OVERRIDE_INFO

```c
// 0xF1F90ECDD790EABF
BOOL _ITEMDATABASE_GET_ITEM_SHOP_OVERRIDE_INFO(int p0, int p1, Any p2, int p3);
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
 "rva": "0x03E8DB40",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SHOP_OVERRIDE_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "Item blocked check, then cost DB table +0x60 record; index < u16 count, copies the 0x30-byte entry (id, int, cost list of 0xC66227DC). Script loops i < 0x007D and matches f_0 against an id, then walks its cost list."
}
```
