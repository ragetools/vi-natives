---
ns: VEHICLE
aliases: ["TRACK_VEHICLE_VISIBILITY"]
confidence: rage.tools estimate low
---
## _TRIGGER_ENGINE_FAILURE

```c
// 0x868063AAEC38E430
void _TRIGGER_ENGINE_FAILURE(Entity p0);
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
 "estimate_evidence": "confidence:low: (vehicle) -> 144a997a0: vehicle component 0x12 (1450572a0) -> 143d317a0 sets bit 15 of +0x10 and fires notify 0xF (bit 13 is the needs-keys bit of 0xE0EF); callers follow it with SET_VEHICLE_ENGINE_ON(false), GET_VEHICLE_ENGINE_HEALTH and smoke ptfx; must sort between _TRAIN_LEAVE_STATION and TRIGGER_TRAIN_WHISTLE; meaning of the bit guessed",
 "scripthook_vi_guess": "TRACK_VEHICLE_VISIBILITY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
