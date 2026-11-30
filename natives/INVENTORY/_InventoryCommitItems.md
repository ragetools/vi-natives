---
ns: INVENTORY
aliases: ["_INVENTORY_APPLY_ITEMS"]
confidence: rage.tools estimate low
---
## _INVENTORY_COMMIT_ITEMS

```c
// 0x33A0BCDC3D828DE9
int _INVENTORY_COMMIT_ITEMS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E899A0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_COMMIT_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "inventory transaction: request type 0x9B813A27962797A4 converted by 143ea3e20 into the 0x14655d0f0 request, no validation step, executor 142ed1540 (same as 0xC9ED) returns result; noun guessed"
}
```
