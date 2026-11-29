---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_ENTITY_AUDIO_ACTIVE

```c
// 0xB2170824FAB89C21
BOOL _IS_ENTITY_AUDIO_ACTIVE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BF4340",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_ENTITY_AUDIO_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity) -> bool: vehicle -> damage component FUN_144db7b80 +0x70 >= 1.0; object -> FUN_144e7d8d0 (component checks, +0x3BC float); called on a tagged prop before 0xE762788D; meaning unread; bracket IS_AMBIENT_SPEECH_DISABLED < x < IS_PED_PAIN_AUDIO_DISABLED"
}
```
