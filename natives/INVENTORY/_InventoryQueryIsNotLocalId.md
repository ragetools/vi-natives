---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_QUERY_IS_NOT_LOCAL_ID

```c
// 0xDFD713058BEEB473
BOOL _INVENTORY_QUERY_IS_NOT_LOCAL_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8ACF0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_QUERY_IS_NOT_LOCAL_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId) -> bool: 1420a0cd0 = !140b7cb40, the negation of 0xB565; shared picks it when 0x3BCD389ECE902BE9() is false"
}
```
