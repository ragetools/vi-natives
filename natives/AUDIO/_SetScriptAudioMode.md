---
ns: AUDIO
confidence: rage.tools estimate low
---
## _SET_SCRIPT_AUDIO_MODE

```c
// 0x9AAB62BB8D2F5ADE
void _SET_SCRIPT_AUDIO_MODE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BF9330",
 "calls": 30,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "AUDIO::_SET_SCRIPT_AUDIO_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144c02cf0: if the default audio listener slot (141977150/141977120, DAT_14aaec160) exists, 14246caa0 writes arg to global DAT_14a9fbdcc; missions pass 3 at start and 0 at cleanup"
}
```
