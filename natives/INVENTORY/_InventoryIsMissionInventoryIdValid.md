---
ns: INVENTORY
aliases: ["_INVENTORY_QUERY_ID_VALID"]
confidence: rage.tools estimate low
---
## _INVENTORY_IS_MISSION_INVENTORY_ID_VALID

```c
// 0x59AA21A0E6CDE74E
BOOL _INVENTORY_IS_MISSION_INVENTORY_ID_VALID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E8AB20",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "INVENTORY::_INVENTORY_IS_MISSION_INVENTORY_ID_VALID",
 "estimate_confidence": "low",
 "estimate_evidence": "true for an id outside the managed class, else true only when the manager's table (+0x1c/+0x20 records of 12-byte entries) lists it; scripts test it with 0xDD3C and !0x4C1C before choosing 0xDFD7/0xB565"
}
```
