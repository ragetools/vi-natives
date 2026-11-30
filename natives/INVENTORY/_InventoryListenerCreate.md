---
ns: INVENTORY
aliases: ["INVENTORY_GET_OBJECT_INVENTORY_ID"]
confidence: rage.tools estimate low
---
## _INVENTORY_LISTENER_CREATE

```c
// 0xE34EDF9C15A49831
int _INVENTORY_LISTENER_CREATE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8ADB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_LISTENER_CREATE",
 "estimate_confidence": "low",
 "estimate_evidence": "two script delegates -> slot index (0/1) of a 2-entry table at 0x1498f7f60, registered via 142ed9ad0, -1 on failure; script creates it lazily and 0x54BB releases the same slot when the subscriber count hits 0"
}
```
