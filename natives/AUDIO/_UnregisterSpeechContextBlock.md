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
 "estimate_evidence": "(hash) -> 144bfaec0: unless flag 147eff158 is set, 141dd0b70 finds the hash in list 147efe968 and removes it (also reached by 0xB730's stop path); scripts call it with 0x900DD947/0x3253C2A5 after STOP_ALL_SCRIPTED_CONVERSIONS and CLEAR_DIALOGUE_HISTORY."
}
```
