---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_CHILD_MOD_ITEMS

```c
// 0xA10B60B3B7652E54
BOOL _GET_VEHICLE_CHILD_MOD_ITEMS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A86220",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_CHILD_MOD_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (mod item, &array) -> bool: 144aac270, mod table DAT_14ab83eb8, enabled +0x19, mod info (144e682e0) list via 1432eb440 (+0x10) copied into the array; shared walks a slot's items (0xE51D7285C47A12D1) and matches child[0] against another mod item; between CAUSE_OF_DESTRUCTION and CLASS_FROM_NAME"
}
```
