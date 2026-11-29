---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_ADD_ITEMS

```c
// 0x89A26B655BE4EE2C
int _INVENTORY_ADD_ITEMS(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E89270",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_ADD_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId, array of 12-byte item requests type 0x77F7E723FE961BD2) -> int result: 143eae9c0 inventory DAT_14a922bd8, checks the array type 0xD21B3990DF027728, converts it (143ea46a0), runs 14583d700; result code default 0x14ab3cd80; called after validator 0xDB7F6CAE1493F80E returned 0; which transaction is not shown"
}
```
