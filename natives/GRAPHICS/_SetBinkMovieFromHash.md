---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _SET_BINK_MOVIE_FROM_HASH

```c
// 0x41A3B779106F0024
int _SET_BINK_MOVIE_FROM_HASH(int p0, BOOL p1, BOOL p2, int p3, BOOL p4, float p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03C12810",
 "calls": 6,
 "arg_cells": 6,
 "return_cells": 1,
 "evidence": "(hash, BOOL, BOOL, int, BOOL, float) -> int: FUN_143c284a0 creates a movie (FUN_143a16090 / FUN_143a15f00 with a 0x2b request), returns -1 on failure, else resolves it with FUN_140dc57f0 (as AC49) and sets the float as start time (FUN_14184ff80); scripts keep the handle and pass it to 0xE309 with a pinned map entity (screens); GTA V SET_BINK_MOVIE takes a name, this a hash; must sort AUDIO_FRONTEN"
}
```
