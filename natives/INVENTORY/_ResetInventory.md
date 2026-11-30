---
ns: INVENTORY
aliases: ["_RESET_LONGARM_CARRY_LIMIT"]
confidence: rage.tools estimate low
---
## _RESET_INVENTORY

```c
// 0xE099B0504524EC04
BOOL _RESET_INVENTORY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A8D840",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_RESET_INVENTORY",
 "estimate_confidence": "low",
 "estimate_evidence": "(inventoryId) -> bool: finds the inventory record (140b44d50 on 14a922bd8) and 141aac8d0(rec+400, rec+0x3cc) restores the stored default limit; returns whether found; scripts pass _INVENTORY_GET_INVENTORY_ID_FROM_PED"
}
```
