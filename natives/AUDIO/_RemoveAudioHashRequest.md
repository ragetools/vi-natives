---
ns: AUDIO
confidence: rage.tools estimate low
---
## _REMOVE_AUDIO_HASH_REQUEST

```c
// 0x5BAB380BB336F715
void _REMOVE_AUDIO_HASH_REQUEST(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF7C50",
 "calls": 10,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_REMOVE_AUDIO_HASH_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "144c04840 under a lock adds (hash, -1, -13, 1) or bumps the count of an entry in a 30-slot list of the audio manager (147efeebc), removing it when the count wraps; scripts pass 0x84623C41 on interaction exits"
}
```
