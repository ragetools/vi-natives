---
ns: ITEMDATABASE
aliases: ["_ITEMDATABASE_GET_ITEM_SELL_COSTS_COUNT"]
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_ITEM_SHOP_OVERRIDES_COUNT

```c
// 0x007D089A5F4A8CBA
Hash _ITEMDATABASE_GET_ITEM_SHOP_OVERRIDES_COUNT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8DBA0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_ITEM_SHOP_OVERRIDES_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "Same blocked-item check, then u16 +0x20 of the cost DB +0x60 record that 0xF1F9 indexes; script uses it as that loop's bound. Noun invented."
}
```
