---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_VEHICLE_MODEL_SLOT_ITEMS

```c
// 0xC08ADF8833F50C7F
BOOL _GET_VEHICLE_MODEL_SLOT_ITEMS(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A86D50",
 "calls": 46,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_MODEL_SLOT_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key hash, sub key, &array) -> table DAT_14a922f48 by key, record+0x10 list (+0x14/+0x18) searched by sub key (1432ebc70), its ints copied into a script array; callers feed the items to 0x59D1 checks; between GET_VEHICLE_MODEL_NUMBER_OF_SEATS and GET_VEHICLE_MODEL_VALUE"
}
```
