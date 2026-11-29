---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_ALLOCATE_FOR_OBJECT

```c
// 0x35495A6A573B5D01
BOOL _INVENTORY_ALLOCATE_FOR_OBJECT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E89330",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_ALLOCATE_FOR_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object) -> bool: 143eae970 resolves the object (14133bbd0) and calls 145dc38b0(DAT_14ab56e30 entity-component manager, object); shared.cs calls it only when INVENTORY_GET_INVENTORY_ID_FROM_OBJECT returned -1 and then reads the id again, suggesting it creates the inventory"
}
```
