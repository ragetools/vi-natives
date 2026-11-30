---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_SCRIPT_AUDIO_MODE

```c
// 0x9AAB62BB8D2F5ADE
void _SET_SCRIPT_AUDIO_MODE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF9330",
 "calls": 30,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_SCRIPT_AUDIO_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "(int): if the calling script's audio slot exists (PREPARE_MUSIC_EVENT/SET_AUDIO_FLAG resolvers) writes the value to global DAT_14a9fbdcc; missions pass 3 at start, 2 mid-mission and 0 at cleanup; meaning of the mode guessed"
}
```
