---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_BUNDLE_PRICE_MODIFIERS

```c
// 0x3FBA615FA8BDD24A
BOOL _ITEMDATABASE_GET_BUNDLE_PRICE_MODIFIERS(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8D460",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "ITEMDATABASE::_ITEMDATABASE_GET_BUNDLE_PRICE_MODIFIERS",
 "estimate_confidence": "low",
 "estimate_evidence": "(key, &array, 0): cost DB 14abb9aa8 table +0x90 lookup then the price-modifier array writer (as _GET_ITEM_PRICE_MODIFIERS); script filters the list with 0xD60F. Bundle noun from its place after _GET_BUNDLE_INFO."
}
```
