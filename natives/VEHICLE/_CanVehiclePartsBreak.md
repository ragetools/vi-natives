---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _CAN_VEHICLE_PARTS_BREAK

```c
// 0xAB22C6F2876507BD
BOOL _CAN_VEHICLE_PARTS_BREAK(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x02B78A80",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_CAN_VEHICLE_PARTS_BREAK",
 "estimate_confidence": "low",
 "estimate_evidence": "returns !(damage component +0x2b0 bit 0), the flag 0x5F3B sets inverted; scripts: if false -> 0x5F3B(veh,true) before damaging a list of body parts (bonnet, bumperf, headlights)"
}
```
