---
ns: INVENTORY
aliases: ["_INVENTORY_APPLY_AWARD"]
confidence: rage.tools estimate low
---
## _INVENTORY_COMMIT_ITEM_ADD

```c
// 0x805257DB900F3DE4
int _INVENTORY_COMMIT_ITEM_ADD(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E89760",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_COMMIT_ITEM_ADD",
 "estimate_confidence": "low",
 "estimate_evidence": "inventory 140b44d50; script request struct must have type 0x00447D103C1B7C54; converted (143ea2210) into a request with vtable 0x14655d160 and a 0x18-byte entry list, validated, then executor 142ed5180 returns a transaction result. Which transaction is guessed"
}
```
