---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _GET_BINK_MOVIE_LOAD_STATE

```c
// 0x0435B9DE747F9CE2
int _GET_BINK_MOVIE_LOAD_STATE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C08CD0",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(slot) -> int: 140dc57c0 -> 140dc57f0 maps slot 0..7 to the handle in DAT_14ab42de0+0x60, the same lookup DRAW_BINK_MOVIE (143c34cc0) makes, then 14020b840 returns its state; scripts wait for 2 before reading 0xCACA84DF879BF2D4(slot) -> 143a1b630 float, after 0xB996FBF1B9CC5802(handle) found the slot; so B996/CACA (now GET_CAM_SPLINE_NODE_INDEX/PHASE) are bink natives, CACA likely GET_BINK_MOVIE_T"
}
```
