---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_SOUND_GLOBAL_VARIABLE

```c
// 0x1D82BA756DD3D2ED
void _SET_SOUND_GLOBAL_VARIABLE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF9490",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_SOUND_GLOBAL_VARIABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, value bits as float) -> 145213d30(hash, value, 0): global hash -> value table (DAT_14aa31a28/48, read by 144f22cb0 from 40 places); the core of 449E; sorts SET_SIREN_WITH_NO_DRIVER < x < 449E"
}
```
