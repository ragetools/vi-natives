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
 "estimate_evidence": "confidence:low: (64-bit key, item key) -> item table DAT_14a922f18 (binary search on +0x20), item+0x19==1 and item+0x28 == key; twin of 0xD6AE for table DAT_14a922f28 (the script uses D6AE for kind 1, this for kind 2, after 0x34EC(key)); what the key and the f18 items are is unread"
}
```
