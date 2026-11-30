---
ns: WEAPON
aliases: ["_GET_DEFAULT_AMMO_TYPES_FOR_INVENTORY_WEAPON"]
confidence: rage.tools estimate low
---
## _GET_DEFAULT_AMMO_LIST_FOR_INVENTORY_ITEM

```c
// 0x9149E478C9BDF1F4
BOOL _GET_DEFAULT_AMMO_LIST_FOR_INVENTORY_ITEM(int p0, Any p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A82AF0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_GET_DEFAULT_AMMO_LIST_FOR_INVENTORY_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds the inventory, then the item, then its weapon info (+0x78 -> +0x28), and 144ab3340 copies the info's +0x110/+0x118 hash list into the script array. gamemodes returns empty when the list has <= 1 entry."
}
```
