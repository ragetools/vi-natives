---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_CONVERSATION_FOCUS

```c
// 0xB953E92F0DCD3D3A
void _SET_CONVERSATION_FOCUS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF87E0",
 "calls": 254,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_CONVERSATION_FOCUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (conversation id): 144c03d40 stores it in conversation manager (DAT_14ab739c0)+0xc20; called at the end of a conversation start helper when a local flag is set; sorts between SET_AUDIO_FLAG and shipped _SET_CONVERSATION_SINGLE_LINE, so SET_CONVERSATION_[A-S] fits, but the reader of +0xc20 was not found (pointer-relative)"
}
```
