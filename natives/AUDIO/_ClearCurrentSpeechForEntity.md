---
ns: AUDIO
confidence: rage.tools estimate low
---
## _CLEAR_CURRENT_SPEECH_FOR_ENTITY

```c
// 0xBEFA10375C914966
BOOL _CLEAR_CURRENT_SPEECH_FOR_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF2990",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_CLEAR_CURRENT_SPEECH_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> bool: resolves the entity's audio entity (FUN_141977810 emitter or FUN_14183b4c0 by type) and posts a listener-context message (FUN_1419770a0(&ctx,8,0)) via FUN_14245c3d0/FUN_142470610; returns whether it had audio; what the message does is unread; bracket CLEAR_CONVERSATION_HISTORY < x < _CLEAR_DIALOGUE_HISTORY"
}
```
