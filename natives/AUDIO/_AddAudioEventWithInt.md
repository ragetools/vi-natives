---
ns: AUDIO
confidence: rage.tools estimate low
---
## _ADD_AUDIO_EVENT_WITH_INT

```c
// 0xED6B56790E9B61F3
void _ADD_AUDIO_EVENT_WITH_INT(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF0820",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_ADD_AUDIO_EVENT_WITH_INT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash,hash,int): thunk FUN_142f72a70 (AVX, not decompiled), the neighbour of 0xF03D's FUN_142f72ad0 (_ADD_AUDIO_EVENT_WITH_ARGS low, which takes an object array); scripts pass a script hash, 0x4837850A / 0x476A2742 and an int after 0xC76DC72F6AB0DF3F; bracket 0xF03D < x < _ADD_CONVERSATION_CALLBACK"
}
```
