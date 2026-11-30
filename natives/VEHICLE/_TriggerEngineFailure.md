---
ns: VEHICLE
aliases: ["TRACK_VEHICLE_VISIBILITY"]
confidence: rage.tools estimate low
---
## _TRIGGER_ENGINE_FAILURE

```c
// 0x868063AAEC38E430
void _TRIGGER_ENGINE_FAILURE(Vehicle p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04A96330",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "VEHICLE::_TRIGGER_ENGINE_FAILURE",
 "estimate_confidence": "low",
 "estimate_evidence": "Sets sticky bit 15 of flags +0x10 on vehicle component 1450572a0 (same word whose bit 13 is needs-keys) and fires notify 0xF; callers follow with SET_VEHICLE_ENGINE_ON false, SET_VEHICLE_UNDRIVEABLE, engine health 0.",
 "scripthook_vi_guess": "TRACK_VEHICLE_VISIBILITY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
