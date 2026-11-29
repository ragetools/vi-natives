---
ns: AUDIO
confidence: rage.tools estimate low
---
## _OVERRIDE_SOUND_FOR_ENTITY

```c
// 0x44A83F2D92D708CB
void _OVERRIDE_SOUND_FOR_ENTITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF6F30",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "AUDIO::_OVERRIDE_SOUND_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, hash): entity vfunc +0x168 audio object, if vfunc +0x48 -> 14246f9e0(audio, hash, 0, 0); one call right after 0x334F (entity radio settings) with 0x184CF4E0; operation unclear; sorts before 0x0F03 and PAUSE_SCRIPTED_CONVERSATION"
}
```
