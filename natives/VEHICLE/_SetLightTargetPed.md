---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _SET_LIGHT_TARGET_PED

```c
// 0x5FC35E2C773B430B
void _SET_LIGHT_TARGET_PED(Entity p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A902A0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_LIGHT_TARGET_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, ped) -> vehicle component 144ec34b0 +0x138 gets the ped (145302dc0, 0 clears); scripts call it after 0x0A0EB658A09199B2(veh,1) and 0x88638E3B8C6873BA(veh,1) with a named ped; must sort below 0xE4DD (SET_LIGHT_ < SET_LIGHTS_); searchlight-style target guessed"
}
```
