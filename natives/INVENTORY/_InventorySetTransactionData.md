---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_SET_TRANSACTION_DATA

```c
// 0xB48FBC6D23CF4507
BOOL _INVENTORY_SET_TRANSACTION_DATA(int p0, int p1, Any* p2);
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
 "estimate": "INVENTORY::_INVENTORY_SET_TRANSACTION_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventory, transaction id, object of type 0xB28E5FA5CA551F78): copies the object's fields into the inventory owner +0x114/+0x118/+0x11c/+0x134/+0x13c; script calls it right after 0xBA84 with the returned id when an optional argument is set"
}
```
