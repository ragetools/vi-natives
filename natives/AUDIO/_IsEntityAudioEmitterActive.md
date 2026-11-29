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
 "estimate_evidence": "confidence:low: (entity, hash) -> bool: entity audio (+0x20 present) list from FUN_144e3bfa0/FUN_144e8f430 searched for an entry with +0x18 == hash, then FUN_1448756c0(entry); bracket IS_AUDIO_SCENE_ACTIVE < 0x5729 < x < 0x58F4 < IS_GAME_IN_CONTROL_OF_MUSIC"
}
```
