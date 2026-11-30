---
ns: PED
aliases: ["_RESET_PED_FACIAL_IDLE_ANIM"]
confidence: rage.tools exe-ghidra-consensus
---
## _RESET_PED_GESTURE_ANIMS

```c
// 0xA87E58867CC7A463
void _RESET_PED_GESTURE_ANIMS(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD4DC0",
 "calls": 21,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(ped) -> 144be4460: component slot 0x21 (the gesture object IS_PED_GESTURING and SET_PED_CAN_PLAY_GESTURE_ANIMS reach) 140392ef0(comp,1) and clears +0x10 bit 0; a script calls it in the branch opposite SET_PED_CAN_PLAY_GESTURE_ANIMS(player,0) | blind second reading: _RESET_PED_GESTURE_ANIMS"
}
```
