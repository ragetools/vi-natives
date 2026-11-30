---
ns: VEHICLE
aliases: ["_GET_IS_VEHICLE_STATE_BIT_SET"]
confidence: rage.tools estimate low
---
## _GET_IS_VEHICLE_SCRIPT_CONTROLLED

```c
// 0x2FB2FA06BE5442A1
BOOL _GET_IS_VEHICLE_SCRIPT_CONTROLLED(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A83B40",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_GET_IS_VEHICLE_SCRIPT_CONTROLLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Vehicle component 144eb34d0 flags +0x10 bit7; scripts gate help prompts on '0x3709(veh) && !this' and '_IS_VEHICLE_GOING_BACKWARDS && !this'; the flag's meaning is a guess."
}
```
