---
ns: INVENTORY
aliases: ["_INVENTORY_SET_TRANSACTION_DATA"]
confidence: rage.tools estimate low
---
## _INVENTORY_SET_TRANSACTION_INFO

```c
// 0xB48FBC6D23CF4507
BOOL _INVENTORY_SET_TRANSACTION_INFO(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8B290",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_SET_TRANSACTION_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "(inventory, transaction id, object typed 0xB28E5FA5CA551F78): copies its fields into the transaction record +0x114/+0x118/+0x11c/+0x134/+0x13c; script calls it right after creating a transaction"
}
```
