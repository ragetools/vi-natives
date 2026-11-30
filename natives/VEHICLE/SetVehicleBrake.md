---
ns: VEHICLE
aliases: ["_SET_VEHICLE_BRAKE_MULTIPLIER"]
confidence: rage.tools exe-behaviour+list-medium
---
## SET_VEHICLE_BRAKE

```c
// 0xA1F1DEE0AEDBD5CF
void SET_VEHICLE_BRAKE(Vehicle p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92090",
 "calls": 30,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "144a9edb0 resolves the vehicle, takes control comp 144ec2d10 and calls 145299b70 with key 0x0E83633C<<32 = joaat(\"brake\"): sets a brake modifier, value 0 removes it, as the GTA V command sets the vehicle's brake; GTA VI takes a float amount (1.0, 1.5, 0 at call sites, one beside TASK_VEHICLE_TEMP_ACTION) where GTA V took a bool named fBrakeAmount; BROKEN_PARTS_DONT_AFFECT_AI_HANDLING is a plane da"
}
```
