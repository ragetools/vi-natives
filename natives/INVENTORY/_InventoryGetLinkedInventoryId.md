---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_GET_LINKED_INVENTORY_ID

```c
// 0xCB42F8FF25FC62F2
int _INVENTORY_GET_LINKED_INVENTORY_ID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8A880",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_GET_LINKED_INVENTORY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId) -> inventoryId: 143ea75a0 inverse of 0x1D70: a reserved id 6..8 is returned as is, any other id is mapped through the pair table (1401036c0); scripts use 0x4C1C to choose between 0x1D70 and this"
}
```
