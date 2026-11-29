---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_SET_TRANSACTION_CALLBACK

```c
// 0xCF585BE8C3E5AD49
BOOL _INVENTORY_SET_TRANSACTION_CALLBACK(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8B1D0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_SET_TRANSACTION_CALLBACK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventory, int, script object): takes a reference on the script object in a TLS pool and registers callback 143ea63d0 on the inventory owner (1413b3f10); true when registered; noun from its use beside the transaction natives"
}
```
