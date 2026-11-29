---
ns: INVENTORY
confidence: rage.tools exe-behaviour-medium
---
## _INVENTORY_TRANSFER_ITEM

```c
// 0x7145869C1D7EF209
BOOL _INVENTORY_TRANSFER_ITEM(int p0, int p1, Any* p2, Any p3, Any* p4, int p5, Any* p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Return value

## Research
```json
{
 "rva": "0x03E8B650",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 1,
 "evidence": "143ea55f0 resolves two inventory ids (two 140b44d50 lookups in DAT_14a922bd8), copies two guids (1410ff7b0) and calls 142edf3b0/142ee0310: moves an item from one inventory to another and outputs the new guid; sorts after _INVENTORY_SWAP_INVENTORY_ITEM"
}
```
