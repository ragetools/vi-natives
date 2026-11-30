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
 "estimate_evidence": "stores the hash in DAT_14aaf3d1c; 144862410(hash,key,data) acts only when its hash equals it and looks keys up in maps 0x14aaf3d20/da0/e20/ea0; scripts set the activity hash (0xF1B97A3B, 0xF45B702C) at mission setup; 0xF905 zeroes it."
}
```
