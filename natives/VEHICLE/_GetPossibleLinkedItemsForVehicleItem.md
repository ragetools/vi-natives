---
ns: VEHICLE
aliases: ["_GET_POSSIBLE_PRESETS_FOR_VEHICLE_ITEM"]
confidence: rage.tools estimate low
---
## _GET_POSSIBLE_LINKED_ITEMS_FOR_VEHICLE_ITEM

```c
// 0x5E7295BC62A9C0D7
void _GET_POSSIBLE_LINKED_ITEMS_FOR_VEHICLE_ITEM(int p0, Any p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04A855D0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_POSSIBLE_LINKED_ITEMS_FOR_VEHICLE_ITEM",
 "estimate_confidence": "low",
 "estimate_evidence": "item hash -> vehicle item table DAT_14a922f20, copies the +0x20 hashes of the item's linked list (+0x2c/+0x30) into the script array, optionally filtered; script returns when the array is empty; noun guessed"
}
```
