---
ns: WEAPON
confidence: rage.tools estimate low
---
## _GET_DEFAULT_AMMO_TYPES_FOR_INVENTORY_WEAPON

```c
// 0x9149E478C9BDF1F4
BOOL _GET_DEFAULT_AMMO_TYPES_FOR_INVENTORY_WEAPON(int p0, Any* p1, Any* p2);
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
 "estimate": "WEAPON::_GET_DEFAULT_AMMO_TYPES_FOR_INVENTORY_WEAPON",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventory id, item key, &int[] out) -> bool: inventory DAT_14a922bd8 and item lookup as 0xC125, then item+0x78 -> +0x28 and 144ab3340 copies the +0x110/+0x118 ammo list hashes into the array; the caller wants more than one; must sort between 0x2E5B (_GET_DEFAULT_AMMO_ITEM_FOR_WEAPON, wave 3 low) and GET_DRIVER_OF_VEHICLE, so DEFAULT is borrowed from that bound"
}
```
