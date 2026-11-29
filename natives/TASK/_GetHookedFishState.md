---
ns: TASK
confidence: rage.tools estimate low
---
## _GET_HOOKED_FISH_STATE

```c
// 0xC0DFB7B3685F237B
BOOL _GET_HOOKED_FISH_STATE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044BE730",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "TASK::_GET_HOOKED_FISH_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_1444f61e0(ped, &int) -> bool: FUN_14031fd00 = ped task 0x1bb in tree +0x650 (peds only), writes task+0x3cc to the out int and returns whether the task runs; only hightechfishing calls it, on PLAYER_PED_ID with &p0->f_1B8; sorts after GET_HOLD_TO_REEL_SETTING_ENABLED and before GET_HUD_SCREEN_POSITION_FROM_WORLD_POSITION, so GET_HO*; the fishing meaning rests on the program"
}
```
