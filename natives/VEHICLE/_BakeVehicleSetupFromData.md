---
ns: VEHICLE
aliases: ["_BAKE_VEHICLE_SETUP_HASH"]
confidence: rage.tools estimate low
---
## _BAKE_VEHICLE_SETUP_FROM_DATA

```c
// 0x07F708582FFBA237
Hash _BAKE_VEHICLE_SETUP_FROM_DATA(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A7F120",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_BAKE_VEHICLE_SETUP_FROM_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "(id, hash, int[]) -> hash: with hash 0 reads the stored vehicle-state record id (list 14a4b9c30, as 0xB06B), else the item from table 14a922f20 plus the hash list, and builds an instance in pool 14a4a03c8 (1432e8450); result goes to 0x6641"
}
```
