---
ns: AUDIO
aliases: ["SET_ENTITY_SOUND_PRESET"]
confidence: rage.tools estimate low
---
## _SET_HORN_AUDIO_TYPE

```c
// 0x49A52CDA1FAD0F2E
BOOL _SET_HORN_AUDIO_TYPE(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF8A80",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_SET_HORN_AUDIO_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, int) -> bool: for a non-ped entity's audio entity (SharedBy25) writes the int at +0x380 and returns 1; one call from a gamemodes setter; only the audio-entity field is known, noun guessed from the SET_HORN_ENABLED neighbour"
}
```
