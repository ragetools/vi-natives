---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_SCRIPTED_AMBIENT_SPEECH_BUSY

```c
// 0x3228AB1245B77A2D
BOOL _IS_SCRIPTED_AMBIENT_SPEECH_BUSY();
```

## Return value

## Research
```json
{
 "rva": "0x04BF67B0",
 "calls": 8,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_SCRIPTED_AMBIENT_SPEECH_BUSY",
 "estimate_confidence": "low",
 "estimate_evidence": "144c06460: returns NOT byte 14a9fbdd3 beside the speech/report manager; scripts start a speech request (0xEF211A4E) only when false"
}
```
