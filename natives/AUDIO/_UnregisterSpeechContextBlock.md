---
ns: AUDIO
confidence: rage.tools estimate low
---
## _UNREGISTER_SPEECH_CONTEXT_BLOCK

```c
// 0xD103E595AE436C39
void _UNREGISTER_SPEECH_CONTEXT_BLOCK(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BFAA00",
 "calls": 173,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_UNREGISTER_SPEECH_CONTEXT_BLOCK",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash): 141dd0b70 removes the hash entry from DAT_147efe968 that C76D adds (same hashes 0xB0F514D6, 0xA1D71BAE, unresolved); GTA V UNBLOCK_SPEECH_CONTEXT_GROUP would fit only if UNLOCK_MISSION_NEWS_STORY (4bfa780) is wrong, and the C76D side cannot be BLOCK_ by its bracket; subsystem unproven"
}
```
