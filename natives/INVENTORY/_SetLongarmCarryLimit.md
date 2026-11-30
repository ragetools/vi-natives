---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _SET_LONGARM_CARRY_LIMIT

```c
// 0x8534B36C6846E0EF
BOOL _SET_LONGARM_CARRY_LIMIT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A90490",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_SET_LONGARM_CARRY_LIMIT",
 "estimate_confidence": "low",
 "estimate_evidence": "(inventoryId, int) -> bool found: inventory map DAT_14a922bd8 record, 141aac8d0(rec+400, n) clamps a carry limit and drops excess weapon items (140d52a40, shared with _GET_HAS_PED_GOT_WEAPON); caller passes _INVENTORY_GET_INVENTORY_ID_FROM_PED, 1"
}
```
