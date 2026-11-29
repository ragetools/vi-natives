---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _RESET_LONGARM_CARRY_LIMIT

```c
// 0xE099B0504524EC04
BOOL _RESET_LONGARM_CARRY_LIMIT(int p0);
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
 "estimate": "INVENTORY::_RESET_LONGARM_CARRY_LIMIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (inventoryId) -> bool: inventory manager DAT_14a922bd8 record (140b44d50), 141aac8d0(rec+400, rec+0x3cc) restores the stored default; 0x8534B36C6846E0EF sets the same limit (+0x234, clamped to +0x24c, items of class 3 counted by 140d52a40 and the excess removed); scripts pass _INVENTORY_GET_INVENTORY_ID_FROM_PED; class 3 = long arms is a guess"
}
```
