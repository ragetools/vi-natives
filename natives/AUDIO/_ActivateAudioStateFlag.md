---
ns: AUDIO
confidence: rage.tools estimate low
---
## _ACTIVATE_AUDIO_STATE_FLAG

```c
// 0xBC148C5D06C16D55
void _ACTIVATE_AUDIO_STATE_FLAG(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF0780",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_ACTIVATE_AUDIO_STATE_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, hash, bool): thunk FUN_142f71db0 (AVX, not decompiled), the family of 0xF03D's FUN_142f72ad0; called as (0xD980A72D, 0x5DC44E7F, state==4) and from class wrappers as (owner hash, key, count>0); bracket ACTIVATE_AUDIO_SLOWMO_MODE < x < 0xF03D < _ADD_CONVERSATION_CALLBACK"
}
```
