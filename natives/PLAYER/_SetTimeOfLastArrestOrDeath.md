---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _SET_TIME_OF_LAST_ARREST_OR_DEATH

```c
// 0x5B05B42C8B16249B
void _SET_TIME_OF_LAST_ARREST_OR_DEATH(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04508EB0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(bool arrested) -> FUN_145f183e0: stores the game time DAT_14abbef40 in DAT_149e24f20 when true, else in DAT_149e24f24; shared passes (reason == 0x2935D83F = joaat arrest) after a death or arrest sequence; DAT_149e24f24 is read only by 0xC8DE3428BE5FEAE4 (now minus stamp, -1 when unset; sorts just before GET_TIME_SINCE_PLAYER_DROVE_AGAINST_TRAFFIC, so GET_TIME_SINCE_LAST_DEATH) and also written by"
}
```
