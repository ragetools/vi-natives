---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _IS_VEHICLE_PRESET_ITEM_FOR_KEY

```c
// 0x68495DFA15517D68
BOOL _IS_VEHICLE_PRESET_ITEM_FOR_KEY(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8A4E0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_PRESET_ITEM_FOR_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "Binary search of item table DAT_14a922f18 by id at +0x20; true when item +0x19==1 and its 64-bit key +0x28 equals the first arg. Twin of 0xD6AE (table f28); native.cs wraps both as kinds 1/2."
}
```
