---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_SPAWN_ITEM

```c
// 0xC18C6FA3D796192A
int _INVENTORY_SPAWN_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8B4D0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_SPAWN_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "request object typed 0x23D1470118D0F6AD (item key, count, reason) copied into a request and submitted via 142ed4920; returns a transaction id, the invalid id when the inventory or request is bad"
}
```
