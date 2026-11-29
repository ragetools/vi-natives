---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _SET_ENTITY_BINK_MOVIE_AUDIO

```c
// 0xF8D32A3691B174F6
void _SET_ENTITY_BINK_MOVIE_AUDIO(int p0, Entity p1, float p2, BOOL p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x03C13210",
 "calls": 15,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_ENTITY_BINK_MOVIE_AUDIO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int movie, entity, float, BOOL): FUN_141745e00 resolves the bink slot (FUN_140dc57f0, as SET_BINK_MOVIE_TIME), then FUN_141745e60 finds/creates the entity's entry in the movie's list of about 16 entity handles (stride 0x14) with the float (-100 in shared, dB) and BOOL: a movie's audio emitted from an entity, like GTA V ATTACH_TV_AUDIO_TO_ENTITY; the name only follows the doubtful "
}
```
