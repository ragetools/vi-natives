---
ns: INVENTORY
confidence: rage.tools estimate low
---
## _INVENTORY_ALLOCATE_FOR_VEHICLE

```c
// 0x3BA6786D32DAC86E
BOOL _INVENTORY_ALLOCATE_FOR_VEHICLE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E89390",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_ALLOCATE_FOR_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: 143eae920 same as 0x35495A6A for a vehicle (FUN_140d35050, 145dc38b0 on DAT_14ab56e30); called when _INVENTORY_GET_INVENTORY_ID_FROM_VEHICLE returned -1, after which the id is read again"
}
```
