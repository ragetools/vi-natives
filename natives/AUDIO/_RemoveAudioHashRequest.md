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
 "estimate_evidence": "confidence:low: 144c04840 -> 142f71b60(hash, -1, -13): adds or refcounts an entry in a 30-slot list of the audio-scene manager (0x147efe930 +0x58c); scripts pass 0x84623C41 around scenario exits"
}
```
