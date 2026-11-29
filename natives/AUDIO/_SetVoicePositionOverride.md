---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_VOICE_POSITION_OVERRIDE

```c
// 0x77105413AE30A73F
void _SET_VOICE_POSITION_OVERRIDE(int p0, int p1, int p2, Vector3 p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04BF9750",
 "calls": 4,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_VOICE_POSITION_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, hash, hash, coords) -> 144341c60: frees and recreates the singletons DAT_14aa553a0/98/90 from 142f6a010(hash); scripts pass three hashes and a fixed position; operation unidentified, name from the earlier estimate"
}
```
