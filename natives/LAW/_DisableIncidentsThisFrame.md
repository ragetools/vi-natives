---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _DISABLE_INCIDENTS_THIS_FRAME

```c
// 0x6BB683296837DCDB
void _DISABLE_INCIDENTS_THIS_FRAME();
```

## Research
```json
{
 "rva": "0x03E83BA0",
 "calls": 22,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "OR byte DAT_14a1e8940,0x8; per-frame 14010e590 moves bits 3/4 down to 1/2 and clears them; mask 0x2a gates the generic incident creator 141c39210 and mask 0x54 the ped incident path 142f48e70; called every frame beside SUPPRESS_CRIME_THIS_FRAME and _SET_DISABLE_PLAYER_WANTED_LEVEL"
}
```
