---
ns: AUDIO
confidence: rage.tools estimate low
---
## _PUSH_ENTITY_AUDIO_SETTINGS

```c
// 0x334FA1E99A0A0520
BOOL _PUSH_ENTITY_AUDIO_SETTINGS(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF73E0",
 "calls": 168,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "AUDIO::_PUSH_ENTITY_AUDIO_SETTINGS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, settings struct) -> bool: copies the struct (category f_8 = 8, hashes resolved as audio objects of types 0x36/0x15/0x121) and applies it per owner via 14183b4c0/1414e4fc0; new: the hashes scripts put in f_10 resolve to radio genres (RADIO_GENRE_CLASSIC_ROCK, radio_genre_hip_hop, radio_genre_club_edm, RADIO_GENRE_UNSPECIFIED) on vehicles, so the settings are at least radio "
}
```
