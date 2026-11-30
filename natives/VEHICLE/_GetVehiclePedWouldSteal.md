---
ns: VEHICLE
aliases: ["_GET_VEHICLE_PED_IS_OWNER"]
confidence: rage.tools estimate low
---
## _GET_VEHICLE_PED_WOULD_STEAL

```c
// 0x1A7C08EC2F2AD549
BOOL _GET_VEHICLE_PED_WOULD_STEAL(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A86E70",
 "calls": 18,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_VEHICLE_PED_WOULD_STEAL",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle component 0x12 with tag 0xe8d5b353 and flag masks 0x1004/0x2000; returns false when ownership checks (1406033b0/140603420) accept the ped, else true; scripts skip use of the vehicle when true."
}
```
