---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_ACTIVE_SCENE_AUDIO_HASH

```c
// 0x19DE3EEC8CAE3A6A
void _SET_ACTIVE_SCENE_AUDIO_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BFAC30",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_ACTIVE_SCENE_AUDIO_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: hash -> 144862400 stores DAT_14aaf3d1c; 144862410(hash, key, data) (caller 141bc00d0) acts only when its hash equals it, then looks the key up in four maps 0x14aaf3d20/da0/e20/ea0 and applies data (145cab400); callers pass cutscene-like hashes (0x2D08EC1E 'clb_party_mcs9_security_remove_rapper'); 0xF905 clears it; noun a guess"
}
```
