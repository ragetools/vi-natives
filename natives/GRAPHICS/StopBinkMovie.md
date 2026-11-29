---
ns: GRAPHICS
confidence: rage.tools exe-behaviour+list
---
## STOP_BINK_MOVIE

```c
// 0x2A7CF556B27DD496
void STOP_BINK_MOVIE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C173C0",
 "calls": 36,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(int movie): FUN_1414a5e50 resolves the slot (FUN_140dc57f0) and FUN_1414a5e90 sets bit 0x40 / clears 0x02 of +0x4f8 and resets the playing byte +0x519; shared calls it after SET_BINK_MOVIE_VOLUME(0)/SET_BINK_MOVIE_TIME(0) and before 0x1F33 (in the RELEASE_ range); sorts after the ANIMPOSTFX stop handlers and before STOP_ENTITY_ANIM"
}
```
