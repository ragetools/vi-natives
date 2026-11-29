---
ns: GRAPHICS
confidence: rage.tools exe-behaviour+list
---
## SET_BINK_MOVIE_AUDIO_FRONTEND

```c
// 0xAC491CAF5FD9421C
void SET_BINK_MOVIE_AUDIO_FRONTEND(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C127C0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "GTA V GRAPHICS::SET_BINK_MOVIE_AUDIO_FRONTEND(int binkMovie, BOOL): FUN_14192a2b0 resolves the movie (FUN_140dc57f0, the resolver 41A3 also uses), stores the BOOL at +0x500/+0x501, then FUN_143a17710(movie, 0xE38FCF16); every call site passes the same handle just given to SET_BINK_MOVIE_TIME (0x68E6); sorts between SCRIPT_OVERRIDE_ENTITY_LOOT_TABLE_PERMANENT and SET_BINK_MOVIE_TIME, the only Bink "
}
```
