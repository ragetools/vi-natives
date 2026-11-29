---
ns: LAW
confidence: rage.tools exe-behaviour
---
## _SET_WANTED_LEVEL_DIFFICULTY_FOR_PED

```c
// 0x6A7ECA88BD1256CE
void _SET_WANTED_LEVEL_DIFFICULTY_FOR_PED(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91D20",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, float): ped law component FUN_1420a0320, stores float at +0x56e4 only if 0<=f<=1; RESET_WANTED_LEVEL_DIFFICULTY (0x7174F351F9D2EB0E, listing) core 143e971f0 resets exactly +0x56e0/+0x56e4; motelambulance passes 0.55/0.8/0.85 next to RESET_WANTED_LEVEL_DIFFICULTY; sorts before _SET_WANTED_LEVEL_FOR_PED (0x3e91db0). The list name SET_WANTED_LEVEL_DIFFICULTY is held by 0xB916583434FD0762 (model",
 "scripthook_vi_guess": "SET_WANTED_LEVEL_DIFFICULTY",
 "scripthook_vi_confidence": "inferred-medium"
}
```
