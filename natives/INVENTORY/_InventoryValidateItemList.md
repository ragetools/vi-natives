---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_VALIDATE_ITEM_LIST

```c
// 0xDB7F6CAE1493F80E
int _INVENTORY_VALIDATE_ITEM_LIST(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8B970",
 "calls": 75,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_VALIDATE_ITEM_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, array) -> int result hash: 0x956464B4 when the inventory is missing, 0x056DF61F when the array is null, 0 on success after a large per-element check (143ea0790); scripts go on to 0xDBEA/0x0F6E only when it returns 0 and cap the list at 64; sorts after _INVENTORY_USE_MISSION_INVENTORY"
}
```
