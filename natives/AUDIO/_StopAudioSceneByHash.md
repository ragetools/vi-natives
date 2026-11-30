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
 "estimate_evidence": "nonzero hash -> 14314db20 on manager DAT_14ab5ce10 (hash-set lookup and removal), the same manager 0x3A04 inserts into; clublaunchparty stops 0x4066440E beside SET_TIME_SCALE(1.0) in cleanup, bankheistfinale stops 0x9B4132F8 that 0x3A04 started."
}
```
