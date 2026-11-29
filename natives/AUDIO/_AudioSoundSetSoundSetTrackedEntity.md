---
ns: AUDIO
confidence: rage.tools estimate low
---
## _AUDIO_SOUND_SET_SOUND_SET_TRACKED_ENTITY

```c
// 0x76135DBC8D4B5FD5
void _AUDIO_SOUND_SET_SOUND_SET_TRACKED_ENTITY(int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF1C40",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_AUDIO_SOUND_SET_SOUND_SET_TRACKED_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (sound idx, entity): pool B (DAT_14aa52808) FUN_144862bd0 stores the entity handle at +0x74 and writes 0x0101 at +0x79; sibling _AUDIO_SOUND_SET_SOUND_SET_ENTITY (5B7B) writes only +0x79=1, so this sets an extra flag +0x7A (meaning unread); bracket SET_ENTITY < x < SET_VARIABLE_FLOAT"
}
```
