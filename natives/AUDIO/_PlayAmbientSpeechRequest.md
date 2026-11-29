---
ns: AUDIO
confidence: rage.tools estimate low
---
## _PLAY_AMBIENT_SPEECH_REQUEST

```c
// 0xEF211A4EE7D4075D
BOOL _PLAY_AMBIENT_SPEECH_REQUEST(Any p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF2D80",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_PLAY_AMBIENT_SPEECH_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (params struct*, bool) -> bool: copies the speech-params struct with the builders PLAY_PED_AMBIENT_SPEECH_NATIVE uses (FUN_1407d1e30/FUN_142aaa9e0) and submits it to manager DAT_14a9f6c28 (FUN_142437ec0); script fills speaker f_2C and line hashes after a crime report and gates on 0x3228; bracket < PLAY_PAIN"
}
```
