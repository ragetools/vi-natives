---
ns: INVENTORY
aliases: ["_INVENTORY_REPLACE_INVENTORY_ITEM"]
confidence: rage.tools estimate low
---
## _INVENTORY_REQUEST_MOVE_ITEM

```c
// 0xBA84388F35C64927
int _INVENTORY_REQUEST_MOVE_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8B110",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_REQUEST_MOVE_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "request object typed 0xEF1C886300B87CD0 (source guid +0x14, new item +0x24, count, reason), validated by the move-item check and submitted via 142ec31f0; returns a transaction id or the invalid id"
}
```
