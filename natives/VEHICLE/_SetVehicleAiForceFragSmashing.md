---
ns: VEHICLE
aliases: ["SET_VEHICLE_ACT_AS_IF_HIGH_SPEED_FOR_FRAG_SMASHING", "_SET_VEHICLE_AI_DRIVER_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_AI_FORCE_FRAG_SMASHING

```c
// 0x17DF6BE4854EEE0A
void _SET_VEHICLE_AI_FORCE_FRAG_SMASHING(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91A80",
 "calls": 25,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_AI_FORCE_FRAG_SMASHING",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, bool): vehicle component 0x1 +0x228 bit0; scripts set 1 right before SET_FORCE_OBJECT_THIS_FRAME around the vehicle; modpapi's SET_VEHICLE_ACT_AS_IF_HIGH_SPEED_FOR_FRAG_SMASHING fits the use but sorts before the window",
 "scripthook_vi_guess": "SET_VEHICLE_ACT_AS_IF_HIGH_SPEED_FOR_FRAG_SMASHING",
 "scripthook_vi_confidence": "inferred-medium"
}
```
