---
ns: AUDIO
confidence: rage.tools estimate low
---
## _CHANGE_ENTITY_AUDIO_MIX_GROUP

```c
// 0xBB4785FF35F169D8
BOOL _CHANGE_ENTITY_AUDIO_MIX_GROUP(Entity p0, int p1, BOOL p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04BF27C0",
 "calls": 28,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "AUDIO::_CHANGE_ENTITY_AUDIO_MIX_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the entity and an audio game object of type 0x36 by hash and attaches it to the entity's audio entity (or via the audio manager); returns success; scripts apply hashes to mission vehicles."
}
```
