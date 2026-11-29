---
ns: ITEMDATABASE
confidence: rage.tools estimate low
---
## _ITEMDATABASE_GET_BUNDLE_PRICE_MODIFIERS

```c
// 0x3FBA615FA8BDD24A
BOOL _ITEMDATABASE_GET_BUNDLE_PRICE_MODIFIERS(int p0, Any* p1, int p2);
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
 "estimate_evidence": "confidence:low: (key, &array, 0) via 141868ff0 then the array writer 1457cfe00, same shape as 0x5C7B; sorts between _GET_BUNDLE_INFO and _GET_FITS_SLOT_COUNT"
}
```
