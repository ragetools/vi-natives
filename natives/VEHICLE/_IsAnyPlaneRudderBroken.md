---
ns: VEHICLE
aliases: ["_IS_ANY_VEHICLE_PART_BROKEN"]
confidence: rage.tools estimate low
---
## _IS_ANY_PLANE_RUDDER_BROKEN

```c
// 0x7B709051A1569264
BOOL _IS_ANY_PLANE_RUDDER_BROKEN(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A888E0",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_IS_ANY_PLANE_RUDDER_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "plane type (+0xfa==1) -> 143827bf0 walks archetype part list (+0x70/+0x78, stride 0xc), true when any part broken; scripts treat it as a wreck condition beside stuck timers"
}
```
