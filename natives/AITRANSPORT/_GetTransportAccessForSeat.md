---
ns: AITRANSPORT
confidence: rage.tools estimate low
---
## _GET_TRANSPORT_ACCESS_FOR_SEAT

```c
// 0xCA9809B20288AFF2
void _GET_TRANSPORT_ACCESS_FOR_SEAT(Entity p0, int p1, Any* p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BF4F00",
 "calls": 2,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "AITRANSPORT::_GET_TRANSPORT_ACCESS_FOR_SEAT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, seat, &bool, &bool): seats component FUN_144eb3780 validates seat+1 (FUN_1451edeb0) and FUN_141fdaef0 writes two seat booleans; script proceeds when the first is set; meaning unread; must sort below GET_TRANSPORT_CONFIG_FLAG"
}
```
