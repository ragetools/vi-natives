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
 "estimate_evidence": "confidence:low: () -> bool: returns NOT DAT_14a9fbdd3, a flag beside the positional speech manager DAT_14a9fbfa0; scripts start a speech request (0xEF21) or conversation only when it is false, next to _IS_ANY_CONVERSATION_PLAYING(1)==0; bracket 0x4924 < x < 0x6212 < IS_SCRIPTED_CONVERSATION_CREATED"
}
```
