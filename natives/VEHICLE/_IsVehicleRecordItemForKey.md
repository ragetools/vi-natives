---
ns: VEHICLE
aliases: ["_IS_VEHICLE_PRESET_MOD_ITEM_FOR_KEY"]
confidence: rage.tools estimate low
---
## _IS_VEHICLE_RECORD_ITEM_FOR_KEY

```c
// 0xD6AEBF3B054E328C
BOOL _IS_VEHICLE_RECORD_ITEM_FOR_KEY(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A8A5A0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_VEHICLE_RECORD_ITEM_FOR_KEY",
 "estimate_confidence": "low",
 "estimate_evidence": "Same search as 0x6849 on item table DAT_14a922f28; item +0x19==1, resolves record +0x10 ->+0x18 to a key (shared with _GET_VEHICLE_MODEL_FROM_ITEM helpers) and compares with the first arg."
}
```
