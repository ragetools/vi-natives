---
ns: VEHICLE
aliases: ["SET_VEHICLE_ACT_AS_IF_HIGH_SPEED_FOR_FRAG_SMASHING"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_AI_DRIVER_ENABLED

```c
// 0x17DF6BE4854EEE0A
void _SET_VEHICLE_AI_DRIVER_ENABLED(Entity p0, BOOL p1);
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
 "estimate": "VEHICLE::_SET_VEHICLE_AI_DRIVER_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> vehicle component 0x1 (144db7a10) +0x228 bit0; callers motelambulance and others with SET_PED_INTO_VEHICLE, SET_FORCE_OBJECT_THIS_FRAME; a placeholder fitting the SET_VEHICLE_AI.. bracket",
 "scripthook_vi_guess": "SET_VEHICLE_ACT_AS_IF_HIGH_SPEED_FOR_FRAG_SMASHING",
 "scripthook_vi_confidence": "inferred-medium"
}
```
