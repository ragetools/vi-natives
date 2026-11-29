---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_ANY_SCRIPTED_SPEECH_PLAYING

```c
// 0x52E7C592801CC7D8
BOOL _IS_ANY_SCRIPTED_SPEECH_PLAYING(BOOL p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF54C0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_ANY_SCRIPTED_SPEECH_PLAYING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool thisScript) -> bool: FUN_142aa6f30, any conversation with state 7 and flag 0x10, optionally owned by the current thread; sorts after _IS_ANY_SCRIPTED_CONVERSATION_PLAYING and before IS_ANY_SPEECH_PLAYING; that 0x10 marks single speech is a guess"
}
```
