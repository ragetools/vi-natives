---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_DOES_PRICE_MODIFIER_APPLY

```c
// 0xD60FBEFE15804600
BOOL _ITEMDATABASE_DOES_PRICE_MODIFIER_APPLY(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8CAF0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_DOES_PRICE_MODIFIER_APPLY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventory, int, int) -> bool via 145867ba0 (inventory lookup DAT_14a922bd8, 141b604c0, 142ec3f40); word from the model estimate; sorts after _ITEMDATABASE_DOES_ITEM_HAVE_TAG"
}
```
