---
ns: VEHICLE
aliases: ["_SET_VEHICLE_CAN_USE_EMERGENCY_LIGHTS"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CAN_OPERATE_LIGHTS

```c
// 0x1AE2DB228675D0A9
void _SET_VEHICLE_CAN_OPERATE_LIGHTS(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A924B0",
 "calls": 15,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_CAN_OPERATE_LIGHTS",
 "estimate_confidence": "low",
 "estimate_evidence": "Lights/siren component (shared with IS_VEHICLE_SIREN_ON, INDICATOR_LIGHTS) byte +0x63 bit 6 = bool; heist scripts set 1 on mission vehicles beside SET_VEHICLE_STRONG and engine-fire disabling; noun is a guess"
}
```
