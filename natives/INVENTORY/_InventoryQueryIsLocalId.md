---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_QUERY_IS_LOCAL_ID

```c
// 0xB565F6212F904127
BOOL _INVENTORY_QUERY_IS_LOCAL_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8AC30",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_QUERY_IS_LOCAL_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId) -> bool: 140b7cb40: registered (140b7cb70) and top byte 0xD0 (144fd5f60); 0xDFD7 returns its negation; which kind 0xD0 marks is unknown"
}
```
