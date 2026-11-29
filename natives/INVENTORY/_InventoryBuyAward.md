---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_BUY_AWARD

```c
// 0xD164F9540BA81328
int _INVENTORY_BUY_AWARD(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E89B20",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_BUY_AWARD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, request object type 0xC2C570759322BA5B) -> int result: 143eabfc0 141a2c0e0 convert, checks +0x1448, 141bdfa40; called after 0x97EF and followed by 0xB48FBC6D23CF4507(inventory, result); near _ITEMDATABASE_GET_PRIORITY_ACCESS_AWARD; the buy reading is the earlier estimate"
}
```
