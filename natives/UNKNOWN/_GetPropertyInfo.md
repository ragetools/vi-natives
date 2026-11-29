---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _GET_PROPERTY_INFO

```c
// 0x34F86AE695B4F660
void _GET_PROPERTY_INFO(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0445E990",
 "calls": 93,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "UNKNOWN::_GET_PROPERTY_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &struct): 1444837b0 looks the hash up in definitions 147bd5be8 (1414d9d20) and copies +0x30/+0x34/+0x38 into the struct plus service data; paired with 0x0BBFCA70F8D303A0 in realestate; sorts GET_PLAYER_SWITCH_TYPE..GET_RANDOM_VEHICLE_NODE"
}
```
