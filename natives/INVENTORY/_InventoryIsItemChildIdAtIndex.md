---
ns: INVENTORY
aliases: ["_INVENTORY_LOOKUP_BUNDLE_ITEM"]
confidence: rage.tools estimate low
---
## _INVENTORY_IS_ITEM_CHILD_ID_AT_INDEX

```c
// 0x223487AAD381956F
int _INVENTORY_IS_ITEM_CHILD_ID_AT_INDEX(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E8AA50",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_IS_ITEM_CHILD_ID_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "same bundle definition (tag 0xA9CC1A47): element index of the array (+0x170, count +0x16c) via 140578db0, returns its item id or default; scripts pass it to 0x8494. Window forces INVENTORY_IS_*"
}
```
