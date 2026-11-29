---
ns: AUDIO
confidence: rage.tools estimate low
---
## _STOP_AUDIO_SCENE_BY_HASH

```c
// 0xB73045758BE4BD10
void _STOP_AUDIO_SCENE_BY_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BFAB90",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_STOP_AUDIO_SCENE_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: hash -> 144bfacf0: nonzero hash -> 14314db20(DAT_14ab5ce10, hash), the manager wave-3 0x3A04 (_START_AUDIO_SCENE_BY_HASH, 1415819b0) starts on; clublaunchparty calls it (0x4066440E) right before SET_TIME_SCALE(1.0); noun follows wave 3 (may be the GTA V slow-motion audio mode); unordered run"
}
```
