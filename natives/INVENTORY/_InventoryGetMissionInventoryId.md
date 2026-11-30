---
ns: INVENTORY
aliases: ["_INVENTORY_GET_LINKED_INVENTORY_ID"]
confidence: rage.tools exe-ghidra-consensus
---
## _INVENTORY_GET_MISSION_INVENTORY_ID

```c
// 0xCB42F8FF25FC62F2
int _INVENTORY_GET_MISSION_INVENTORY_ID(int inventoryId);
```

## Parameters
* **inventoryId**:

## Return value

## Research
```json
{
 "rva": "0x03E8A880",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "inverse of 0x1D70: a reserved (mission) id is returned as is, any other id is mapped through the pair table (+0x2c/+0x30), -1 if none; scripts use it when 0x4C1C(id) is false | blind second reading: _INVENTORY_GET_MISSION_INVENTORY_ID"
}
```
