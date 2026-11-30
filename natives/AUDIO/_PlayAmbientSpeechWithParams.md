---
ns: AUDIO
aliases: ["_PLAY_AMBIENT_SPEECH_REQUEST"]
confidence: rage.tools exe-ghidra-medium
---
## _PLAY_AMBIENT_SPEECH_WITH_PARAMS

```c
// 0xEF211A4EE7D4075D
BOOL _PLAY_AMBIENT_SPEECH_WITH_PARAMS(Any* speechParams, BOOL p1);
```

## Parameters
* **speechParams**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF2D80",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Copies a speech-params struct with the builders PLAY_PED_AMBIENT_SPEECH_NATIVE uses and submits it to the speech manager, returning success; script fills a struct with line/voice hashes and calls it once.",
 "estimate": "AUDIO::_PLAY_AMBIENT_SPEECH_REQUEST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (params struct*, bool) -> bool: copies the speech-params struct with the builders PLAY_PED_AMBIENT_SPEECH_NATIVE uses (FUN_1407d1e30/FUN_142aaa9e0) and submits it to manager DAT_14a9f6c28 (FUN_142437ec0); script fills speaker f_2C and line hashes after a crime report and gates on 0x3228; bracket < PLAY_PAIN"
}
```
