---
ns: AUDIO
confidence: rage.tools estimate low
---
## _IS_ENTITY_AUDIO_EMITTER_ACTIVE

```c
// 0x74C4241B2912BA19
BOOL _IS_ENTITY_AUDIO_EMITTER_ACTIVE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF5710",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_IS_ENTITY_AUDIO_EMITTER_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "Entity audio list (144e3bfa0/144e8f430) searched for an entry whose +0x18 equals the hash, then 1448756c0(entry) decides; sorts after IS_CUTSCENE_PLAYING, before 0x58F4"
}
```
