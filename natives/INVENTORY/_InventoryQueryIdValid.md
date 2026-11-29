---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_QUERY_ID_VALID

```c
// 0x59AA21A0E6CDE74E
BOOL _INVENTORY_QUERY_ID_VALID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8AB20",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_QUERY_ID_VALID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId) -> bool: 140604e10 true for an id not registered (144fd5f10 false), else true when 140604e50 finds its record; shared tests it with 0xDD3C and !0x4C1C before choosing 0xDFD7 / 0xB565"
}
```
