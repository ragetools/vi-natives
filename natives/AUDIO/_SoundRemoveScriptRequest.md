---
ns: AUDIO
aliases: ["_SPEECH_REMOVE_GROUP_REQUEST"]
confidence: rage.tools estimate low
---
## _SOUND_REMOVE_SCRIPT_REQUEST

```c
// 0x920E2B0799F57078
void _SOUND_REMOVE_SCRIPT_REQUEST(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF9960",
 "calls": 1216,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_SOUND_REMOVE_SCRIPT_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "(id 1..96): removes the entry A029 added from the calling script's audio slot list +0x198 and unlinks it from the global per-id list (1414dc670); scripts pair it with A029 (e.g. 65); noun guessed"
}
```
