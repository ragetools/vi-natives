---
ns: VEHICLE
aliases: ["SET_VEHICLE_CHEAT_POWER_INCREASE"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_CONTROL_RESPONSE_SCALE

```c
// 0xAD41E5E73182066B
void _SET_VEHICLE_CONTROL_RESPONSE_SCALE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A92630",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_CONTROL_RESPONSE_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, float) -> 144a9e620: control component 144ec2d10 sub-object +0x78: 14515da50 reads its settings struct, first float = value, 1410488a0 applies it; one call (moneykidnap, 0.5) beside SET_VEHICLE_ENGINE_CAN_DEGRADE; sorts after 0x50A8 in the SET_VEHICLE_C.. run; which control setting is open",
 "scripthook_vi_guess": "SET_VEHICLE_CHEAT_POWER_INCREASE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
