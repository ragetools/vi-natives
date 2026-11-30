---
ns: VEHICLE
aliases: ["SET_VEHICLE_ACT_AS_IF_HAS_SIREN_ON"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_AI_CAN_USE_SIREN

```c
// 0x313396396BBC68B5
void _SET_VEHICLE_AI_CAN_USE_SIREN(Vehicle p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A91A20",
 "calls": 51,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_AI_CAN_USE_SIREN",
 "estimate_confidence": "low",
 "estimate_evidence": "(vehicle, bool): vehicle flags component 0x30011 +0x10 bit0, notify 0, then posts an on/off event (1402e5b80); set 1 on armoured/police vehicles with engine on and SET_VEHICLE_INFLUENCES_WANTED_LEVEL; modpapi ACT_AS_IF_HAS_SIREN_ON sorts outside window",
 "scripthook_vi_guess": "SET_VEHICLE_ACT_AS_IF_HAS_SIREN_ON",
 "scripthook_vi_confidence": "inferred-medium"
}
```
