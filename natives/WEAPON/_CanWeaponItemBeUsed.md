---
ns: WEAPON
confidence: rage.tools estimate low
---
## _CAN_WEAPON_ITEM_BE_USED

```c
// 0xD7FA81D97726E299
BOOL _CAN_WEAPON_ITEM_BE_USED(int p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A7F750",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "WEAPON::_CAN_WEAPON_ITEM_BE_USED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventory id, item object, int) -> bool: 140b44d50(DAT_14a922bd8, id) finds an inventory, the item is keyed (1410ff7b0) and looked up (140c59a70), 142ee4050(item, inventory, int) decides; after CAN_USE_WEAPON_ON_PARACHUTE"
}
```
