---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _SET_MISSION_HUD_TIMER_DURATION

```c
// 0xA99153DE76E59E09
void _SET_MISSION_HUD_TIMER_DURATION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044CDF70",
 "calls": 41,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(int ms): gated setter -> FUN_142396500 writes int +0x16c, binding +0x78; script mirror f_A8; values 300000/180000 (0x493E0/0x2BF20) chosen per mission and stored with start time GET_GAME_TIMER, followed by 0x0FEB; 60000 and 220000 elsewhere"
}
```
