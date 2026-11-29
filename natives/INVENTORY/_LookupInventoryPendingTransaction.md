---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _LOOKUP_INVENTORY_PENDING_TRANSACTION

```c
// 0xC64DB284D4D105EB
BOOL _LOOKUP_INVENTORY_PENDING_TRANSACTION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8E650",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_LOOKUP_INVENTORY_PENDING_TRANSACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventory id) -> maps it (143e9a570) and searches table 0x147ed16a0 (0x68-byte entries keyed +0x28/+0x2c, -1) under its lock; script skips a transaction when it is true; verb invented to sort after LOG2"
}
```
