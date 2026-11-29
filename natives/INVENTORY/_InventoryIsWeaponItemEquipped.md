---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_IS_WEAPON_ITEM_EQUIPPED

```c
// 0xDF7F8024FCA558F1
BOOL _INVENTORY_IS_WEAPON_ITEM_EQUIPPED(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8AD50",
 "calls": 75,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_IS_WEAPON_ITEM_EQUIPPED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, &guid) -> bool: item by guid (145416470 on inventory+0x10), its type (vfunc +8) must be 0x4DD307D3, then 1404e2e40 walks the parent chain (+0x30) to the +0x70 root entry of the inventory; namespace votes WEAPON; the type hash is unresolved, so weapon is a guess"
}
```
