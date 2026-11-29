---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CAN_USE_EMERGENCY_LIGHTS

```c
// 0x1AE2DB228675D0A9
void _SET_VEHICLE_CAN_USE_EMERGENCY_LIGHTS(Entity p0, BOOL p1);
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
 "estimate": "VEHICLE::_SET_VEHICLE_CAN_USE_EMERGENCY_LIGHTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> component 0x1c +0x63 bit6; callers bankheistfinale with SET_TRANSPORT_CONFIG_FLAG, SET_CURRENT_PED_WEAPON; name guessed from the component's light-state siblings"
}
```
