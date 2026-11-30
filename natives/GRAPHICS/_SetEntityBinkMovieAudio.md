---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-consensus
---
## _SET_ENTITY_BINK_MOVIE_AUDIO

```c
// 0xF8D32A3691B174F6
void _SET_ENTITY_BINK_MOVIE_AUDIO(int binkMovie, Entity p1, float volume, BOOL toggle);
```

## Parameters
* **binkMovie**:
* **p1**:
* **volume**:
* **toggle**:

## Research
```json
{
 "rva": "0x03C13210",
 "calls": 15,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(movie, entity, float, BOOL): resolves the bink slot (as SET_BINK_MOVIE_TIME), finds/creates the entity's entry in the movie's emitter list; scripts call it after _ATTACH_BINK_MOVIE_TO_ENTITY_RENDER_TARGET with 1.0, and -100.0 to silence. | blind second reading: _SET_BINK_MOVIE_AUDIO_ENTITY"
}
```
