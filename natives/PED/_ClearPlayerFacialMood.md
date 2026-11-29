---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_PLAYER_FACIAL_MOOD

```c
// 0xCFD4D778F92C407C
void _CLEAR_PLAYER_FACIAL_MOOD(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC8770",
 "calls": 99,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "ped -> facial component FUN_1450bcca0 (also used by CLEAR_FACIAL_IDLE_ANIM_OVERRIDE, PLAY_FACIAL_ANIM); FUN_1404f2ef0 zeroes +0xa0 when it holds the calling thread id: +0xa0 is the owner thread that _SET_PLAYER_FACIAL_MOOD's FUN_140863610 stores; sorts after _CLEAR_PERSCHAR_OUTFIT"
}
```
