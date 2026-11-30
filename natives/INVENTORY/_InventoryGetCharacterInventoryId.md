---
ns: INVENTORY
aliases: ["_INVENTORY_GET_BASE_INVENTORY_ID"]
confidence: rage.tools estimate low
---
## _INVENTORY_GET_CHARACTER_INVENTORY_ID

```c
// 0x1D700EA3D8997483
int _INVENTORY_GET_CHARACTER_INVENTORY_ID(int p0);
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
 "estimate": "INVENTORY::_INVENTORY_GET_CHARACTER_INVENTORY_ID",
 "estimate_confidence": "low",
 "estimate_evidence": "id not managed -> -1; reserved (mission) id -> its paired id from the pair table (+0x2c/+0x30), else returns the id; inverse of 0xCB42; scripts pick it when 0x4C1C(id) is true"
}
```
