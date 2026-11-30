---
ns: INVENTORY
aliases: ["_INVENTORY_SET_CHILD_QUERY_PARAMS"]
confidence: rage.tools estimate low
---
## _INVENTORY_SET_TRANSACTION_REQUEST_INFO

```c
// 0xDBEAF62AAB3C57DD
BOOL _INVENTORY_SET_TRANSACTION_REQUEST_INFO(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8B350",
 "calls": 45,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_SET_TRANSACTION_REQUEST_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "(index < 15, object typed 0xB28E5FA5CA551F78): writes the same +0x114..+0x13c fields as 0xB48F into slot 0x1498f7370[index]; scripts call it after 0xDB7F validation succeeds with the pending request id"
}
```
