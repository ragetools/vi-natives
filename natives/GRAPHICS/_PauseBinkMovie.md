---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _PAUSE_BINK_MOVIE

```c
// 0xC8E7BC3D89BC19D4
void _PAUSE_BINK_MOVIE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0FA20",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(movie id) -> 143c2ad60: 140dc57f0 maps the id through the bink slot table (DAT_14ab42de0 +0x60, ids 0..7, -1 none), 143a1b660 takes the movie and, when its state (+0x4f8 & 3) is 2 (playing), calls 143a17680(movie, 0); ids come from 0x41A3 (sits just before SET_BINK_MOVIE_TIME, i.e. SET_BINK_MOVIE) and alternate with 0xA501 (play) on the same ids; STOP_ sorts after PIN_, so PAUSE_"
}
```
