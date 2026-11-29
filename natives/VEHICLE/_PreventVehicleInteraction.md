---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _PREVENT_VEHICLE_INTERACTION

```c
// 0x7B979FB614C5499E
void _PREVENT_VEHICLE_INTERACTION(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8C8C0",
 "calls": 11,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_PREVENT_VEHICLE_INTERACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (veh,bool): comp 0xC (144ec2d10) -> 143d20500: same property 0xA20456F1=bool as 0x2B04 then value 0x32; called after ROLL_UP_WINDOW/REMOVE_VEHICLE_WINDOW on all four windows and when a lock state (0xB0FD) is 1 or 2"
}
```
