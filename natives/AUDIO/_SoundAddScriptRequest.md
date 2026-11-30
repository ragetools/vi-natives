---
ns: AUDIO
aliases: ["_SPEECH_ADD_GROUP_REQUEST"]
confidence: rage.tools estimate low
---
## _SOUND_ADD_SCRIPT_REQUEST

```c
// 0xA029C510F280295A
void _SOUND_ADD_SCRIPT_REQUEST(int p0, int p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF9900",
 "calls": 1311,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_SOUND_ADD_SCRIPT_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "(id 1..96, mode, bool): adds or updates {id,mode,bool} in the calling script's audio slot list (+0x198) and links it into the sorted global per-id list 14aa27210; 920E removes it; 1311 call sites; noun guessed"
}
```
