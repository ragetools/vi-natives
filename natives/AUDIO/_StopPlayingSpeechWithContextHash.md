---
ns: AUDIO
aliases: ["_STOP_PERSCHAR_SPEECH"]
confidence: rage.tools estimate low
---
## _STOP_PLAYING_SPEECH_WITH_CONTEXT_HASH

```c
// 0x965193DF5816D9E3
void _STOP_PLAYING_SPEECH_WITH_CONTEXT_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF9B50",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_STOP_PLAYING_SPEECH_WITH_CONTEXT_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash): under rw-lock DAT_14ab45ca8 walks 23 slots of 0x100 at 14ab44500, and for each active slot of type 4 whose hash equals the argument stops it (145857fa0); scripts pass 0x2D76A6BF; subsystem unidentified"
}
```
