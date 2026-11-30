---
ns: VEHICLE
aliases: ["_SET_DRIVER_SEAT_INDEX"]
confidence: rage.tools estimate low
---
## _SET_ENFORCED_DRIVER_SEAT

```c
// 0x1A527EDDB4568D2F
void _SET_ENFORCED_DRIVER_SEAT(Vehicle p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF88D0",
 "calls": 41,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_ENFORCED_DRIVER_SEAT",
 "estimate_confidence": "low",
 "estimate_evidence": "vehicle seat manager: for index -1/0 stores index+1 at +0x40 and moves flag 0x2000 from the old seat occupant to the new one; scripts pass -1 on vehicles the player rides in but does not drive"
}
```
