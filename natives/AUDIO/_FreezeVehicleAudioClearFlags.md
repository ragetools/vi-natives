---
ns: AUDIO
confidence: rage.tools estimate low
---
## _FREEZE_VEHICLE_AUDIO_CLEAR_FLAGS

```c
// 0xF71B58FBDB6F515E
void _FREEZE_VEHICLE_AUDIO_CLEAR_FLAGS(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF2C60",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::_FREEZE_VEHICLE_AUDIO_CLEAR_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle): same +0xF38 record as 29BC; clears word +0 and frees the record when all fields are zero; watercraftdog calls it on the boat when the player boards; names keep the pair in address order"
}
```
