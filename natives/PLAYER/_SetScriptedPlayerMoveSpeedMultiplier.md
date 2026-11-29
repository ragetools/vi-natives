---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _SET_SCRIPTED_PLAYER_MOVE_SPEED_MULTIPLIER

```c
// 0x80F03F9F84F9BF26
void _SET_SCRIPTED_PLAYER_MOVE_SPEED_MULTIPLIER(float p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C3BE0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(float, bool) -> FUN_1444ed960: DAT_146d31440 = float, DAT_146d31444 = bool; FUN_140fdc440 (move speed of the local player DAT_14ab56e38) multiplies the speed by it when > 0, before the clamp if the bool is set, after it otherwise; reset by 0x4670; scripts lerp 0..10; SET_RUN_SPRINT_MULTIPLIER_FOR_PLAYER sorts here too but takes (player, float)"
}
```
