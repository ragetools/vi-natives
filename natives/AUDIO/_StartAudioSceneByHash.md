---
ns: AUDIO
confidence: rage.tools estimate low
---
## _START_AUDIO_SCENE_BY_HASH

```c
// 0x3A047146DD236909
void _START_AUDIO_SCENE_BY_HASH(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BFABE0",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::_START_AUDIO_SCENE_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, bool) -> 1415819b0(DAT_14ab5ce10, hash, bool, 0); 0xB730 (hash) -> 14314db20 on the same manager is its stop; callers start it around SET_TIME_SCALE slow motion and stop it when the scale returns to 1.0; noun taken from GTA V START/STOP_AUDIO_SCENE, not from the code"
}
```
