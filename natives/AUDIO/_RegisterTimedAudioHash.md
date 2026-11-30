---
ns: AUDIO
aliases: ["_REGISTER_SPEECH_CONTEXT_BLOCK"]
confidence: rage.tools estimate low
---
## _REGISTER_TIMED_AUDIO_HASH

```c
// 0xC76DC72F6AB0DF3F
void _REGISTER_TIMED_AUDIO_HASH(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF7C00",
 "calls": 133,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_REGISTER_TIMED_AUDIO_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "142f711b0 adds or updates a 0x30-byte entry (hash, game time + ms or -1, flags, player ped and position) in table 147efe968 of the audio manager; 133 call sites pass (hash, 16000/-1, flags)"
}
```
