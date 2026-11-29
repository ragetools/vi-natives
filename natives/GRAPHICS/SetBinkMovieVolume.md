---
ns: GRAPHICS
confidence: rage.tools exe-behaviour+list
---
## SET_BINK_MOVIE_VOLUME

```c
// 0x1EB7555E83290BD6
void SET_BINK_MOVIE_VOLUME(int p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C128E0",
 "calls": 36,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(int movie, float): same slot resolver FUN_140dc57f0, converts the linear value to dB (log2 x 6.0206 = 20*log10(2), constant at 0x14615b71c) and stores +0x4f4, then adds the base volume and pushes it to the voice (FUN_1418bea90); scripts set 0 before stopping; TIME < VOLUME matches address order"
}
```
