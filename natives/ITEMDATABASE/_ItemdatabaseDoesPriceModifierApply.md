---
ns: ITEMDATABASE
confidence: rage.tools exe-ghidra-medium
---
## _ITEMDATABASE_DOES_PRICE_MODIFIER_APPLY

```c
// 0xD60FBEFE15804600
BOOL _ITEMDATABASE_DOES_PRICE_MODIFIER_APPLY(Hash modifier, int item, int inventoryId);
```

## Parameters
* **modifier**:
* **item**:
* **inventoryId**:

## Return value

## Research
```json
{
 "rva": "0x03E8CAF0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "145867ba0: looks up inventory (DAT_14a922bd8) and the modifier record (141b604c0), checks arg in its list (+8/+0x10) and a +0x38 condition. Scripts filter the list from 0x3FBA/_GET_AWARD_PRICE_MODIFIERS with it, then fill each kept one with 0xF84A.",
 "estimate": "ITEMDATABASE::_ITEMDATABASE_DOES_PRICE_MODIFIER_APPLY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventory, int, int) -> bool via 145867ba0 (inventory lookup DAT_14a922bd8, 141b604c0, 142ec3f40); word from the model estimate; sorts after _ITEMDATABASE_DOES_ITEM_HAVE_TAG"
}
```
