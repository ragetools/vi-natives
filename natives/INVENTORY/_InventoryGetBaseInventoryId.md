---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_GET_BASE_INVENTORY_ID

```c
// 0x1D700EA3D8997483
int _INVENTORY_GET_BASE_INVENTORY_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8A020",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_GET_BASE_INVENTORY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId) -> inventoryId: 143ea84f0 -1 if not registered (144fd5f10); if the id is one of the reserved ids 6..8 (1413f4ab0) returns its paired id via 1401036c0 (pair table +0x2c/+0x30), else the id itself; 0xCB42 is the inverse mapping; scripts accept either form"
}
```
