---
ns: AUDIO
aliases: ["_SET_CONVERSATION_FOCUS"]
confidence: rage.tools estimate low
---
## _SET_CONVERSATION_PLAYBACK_HANDLE

```c
// 0xB953E92F0DCD3D3A
void _SET_CONVERSATION_PLAYBACK_HANDLE(int p0);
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
 "estimate": "AUDIO::_SET_CONVERSATION_PLAYBACK_HANDLE",
 "estimate_confidence": "low",
 "estimate_evidence": "stores the conversation id at conversation manager (DAT_14ab739c0)+0xc20; 254 calls at the end of a conversation start helper after _PLAY_SCRIPTED_CONVERSATION when a flag is set; noun guessed"
}
```
