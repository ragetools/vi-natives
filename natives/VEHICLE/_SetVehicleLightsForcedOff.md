---
ns: VEHICLE
aliases: ["SET_VEHICLE_LIGHT_MULTIPLIER"]
confidence: rage.tools estimate low
---
## _SET_VEHICLE_LIGHTS_FORCED_OFF

```c
// 0xD5CB7CBD91099B78
void _SET_VEHICLE_LIGHTS_FORCED_OFF(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A93BB0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_SET_VEHICLE_LIGHTS_FORCED_OFF",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle, bool) -> 144a9cef0: lights component 0x1c (144e9dbe0) byte +0x63 bit 1 = bool, then 144ec4230(comp, 4, 1, 0, 0) refreshes the light state; always 1 when scripts park a vehicle (SET_VEHICLE_DOORS_SHUT, SET_VEHICLE_ENGINE_ON(0), SET_VEHICLE_HANDBRAKE(1)); sorts in SET_VEHICLE_KEEP_ENGINE_ON_WHEN_ABANDONED..SET_VEHICLE_LIGHTS (LIGHTS_ suffix sorts before LIGHTS)",
 "scripthook_vi_guess": "SET_VEHICLE_LIGHT_MULTIPLIER",
 "scripthook_vi_confidence": "inferred-medium"
}
```
