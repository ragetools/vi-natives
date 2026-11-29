---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_UNEQUIP_ITEM

```c
// 0x14CF9C31606769B5
int _INVENTORY_UNEQUIP_ITEM(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E8B790",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_UNEQUIP_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: Request type 0x86BA714288F9BB91 (guid +0x14, slot byte +0x24 taken from the item's current slot, reason 0x5FC0CEBB, object +0x28), validated then submitted, returns a transaction id; sorts before _INVENTORY_USE_MISSION_INVENTORY"
}
```
