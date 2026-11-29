---
ns: AUDIO
confidence: rage.tools estimate low
---
## _FORCE_ENTITY_SPEECH_ENABLED

```c
// 0xBB80969118514B90
void _FORCE_ENTITY_SPEECH_ENABLED(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF2B10",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_FORCE_ENTITY_SPEECH_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, bool): FUN_144c0e180 resolves through FUN_141a0d960 and calls FUN_141a978c0(x,1,0,1,1) then FUN_141a97720(x,0,b); always called with 1; name is the earlier model guess; bracket 0x114F < x < FREEZE_MICROPHONE"
}
```
