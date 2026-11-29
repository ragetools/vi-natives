---
ns: GRAPHICS
confidence: rage.tools exe-behaviour+list
---
## SET_BINK_MOVIE_TIME

```c
// 0x68E60CFD8037E898
void SET_BINK_MOVIE_TIME(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C12890",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(int movie, float): FUN_140dc57f0 maps the script slot to a movie handle (the GTA V command's GetHandleFromScriptSlot), clamps progress 0..100 and stores frame +0x1cc = p*0.01*(frames-1)+1; only candidate, sits after the bink create (41A3) and before VOLUME"
}
```
