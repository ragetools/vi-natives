---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_MOD_ITEMS_FOR_SLOT

```c
// 0x0E0FD900737C79F8
void _GET_MOD_ITEMS_FOR_SLOT(Entity p0, int p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04A84430",
 "calls": 3,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_MOD_ITEMS_FOR_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CVehicle, int slot, &array, &array) void: fills two script arrays (140aeb590/140e5eee0) through 143817a10; shared calls it instead of 0xE51D7285C47A12D1 (same arguments without the slot) when a slot is given; noun guessed"
}
```
