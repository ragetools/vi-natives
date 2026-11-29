---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_SCRIPTED_CONVERSATION_INTERRUPTED

```c
// 0x5BFCB7262F8CF3E0
BOOL _IS_SCRIPTED_CONVERSATION_INTERRUPTED(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF68B0",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_SCRIPTED_CONVERSATION_INTERRUPTED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144c063d0: conversation state +0x19c == 7, or flag +0x218 bit 5 while state < 6; scripts restart or skip a conversation on it; between _IS_SCRIPTED_CONVERSATION_CREATED and IS_SCRIPTED_CONVERSATION_LOADED",
 "scripthook_vi_guess": "IS_AUDIO_SCENE_ACTIVE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
