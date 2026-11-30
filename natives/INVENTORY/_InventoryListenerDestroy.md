---
ns: INVENTORY
aliases: ["INVENTORY_INVALIDATE_ITEM_CACHE"]
confidence: rage.tools estimate low
---
## _INVENTORY_LISTENER_DESTROY

```c
// 0x54BBBDF3456E23C5
void _INVENTORY_LISTENER_DESTROY(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E8AED0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "INVENTORY::_INVENTORY_LISTENER_DESTROY",
 "estimate_confidence": "low",
 "estimate_evidence": "(index < 2) -> vfunc +8 on the 0x1498f7f60 slot that 0xE34E hands out; shared.cs calls it when the delegate list of that listener becomes empty"
}
```
