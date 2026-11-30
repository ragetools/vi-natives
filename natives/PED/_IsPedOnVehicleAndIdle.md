---
ns: PED
aliases: ["_IS_PED_AVAILABLE_FOR_CONVERSATION"]
confidence: rage.tools estimate low
---
## _IS_PED_ON_VEHICLE_AND_IDLE

```c
// 0xCDD971810F05C6DB
BOOL _IS_PED_ON_VEHICLE_AND_IDLE(Ped p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BFAAC0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PED::_IS_PED_ON_VEHICLE_AND_IDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "ped -> 140b436b0(ped,2) (shared with IS_PED_ON_VEHICLE, IS_PED_ENTERING/EXITING_TRANSPORT) must be true, then false if any engine task 0x93,0x85,0x24,0x9a,0x9e,0x9f,0x49 runs; one story000 call on a perschar ped switches to state 21."
}
```
