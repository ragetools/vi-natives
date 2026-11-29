---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _ATTACH_BINK_MOVIE_TO_ENTITY_RENDER_TARGET

```c
// 0x48A2E72C85A0662A
void _ATTACH_BINK_MOVIE_TO_ENTITY_RENDER_TARGET(int p0, Entity p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C05A40",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "(movie, entity, target hash): 1415a0850 maps the movie (140dc57f0) onto the entity's named target; scripts follow with 0xF8D3 (entity movie audio) and SET_BINK_MOVIE_VOLUME on the same movie; sorts before 9260 (suffix before base) and ATTACH_ENTITY_TO_ENTITY_PHYSICALLY"
}
```
