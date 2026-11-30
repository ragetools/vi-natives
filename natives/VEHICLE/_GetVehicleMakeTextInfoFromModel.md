---
ns: VEHICLE
aliases: ["GET_VEHICLE_ITEM_HAS_TAG"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_MAKE_TEXT_INFO_FROM_MODEL

```c
// 0x71BAF6DA5F71A88F
BOOL _GET_VEHICLE_MAKE_TEXT_INFO_FROM_MODEL(Any p0, Any* p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A869B0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_MAKE_TEXT_INFO_FROM_MODEL",
 "estimate_confidence": "low",
 "estimate_evidence": "Model -> make record (DAT_14a922f38): writes record +0x10 via text helper and +0x18 hash to the two out pointers, returns true when found. Only a native.cs wrapper."
}
```
