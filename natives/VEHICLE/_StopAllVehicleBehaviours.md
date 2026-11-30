---
ns: VEHICLE
aliases: ["_SET_VEHICLE_DRIVER_AI_RESET"]
confidence: rage.tools estimate low
---
## _STOP_ALL_VEHICLE_BEHAVIOURS

```c
// 0x0261F9CB4CC307DC
void _STOP_ALL_VEHICLE_BEHAVIOURS(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD050",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_STOP_ALL_VEHICLE_BEHAVIOURS",
 "estimate_confidence": "low",
 "estimate_evidence": "vehicle driver AI component reset: clears slot tables, lists and timers (14114d600, 140e51440); scripts call it right after _CLEAR_VEHICLE_TASKS and before bringing the vehicle to a halt"
}
```
