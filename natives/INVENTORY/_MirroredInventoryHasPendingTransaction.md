---
ns: INVENTORY
aliases: ["_LOOKUP_INVENTORY_PENDING_TRANSACTION"]
confidence: rage.tools estimate low
---
## _MIRRORED_INVENTORY_HAS_PENDING_TRANSACTION

```c
// 0xC64DB284D4D105EB
BOOL _MIRRORED_INVENTORY_HAS_PENDING_TRANSACTION(int p0);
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
 "estimate": "INVENTORY::_MIRRORED_INVENTORY_HAS_PENDING_TRANSACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the inventory id (143e9a570, shared with _INVENTORY_RELEASE_ITEM_COLLECTION), then under lock searches table 0x147ed16a0 (0x68-byte entries) for +0x28 == id and +0x2c == -1; script skips when true. Noun guessed."
}
```
