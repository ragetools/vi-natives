---
ns: PLAYER
confidence: rage.tools estimate medium
---
## _SET_DISABLE_PLAYER_WANTED_LEVEL

```c
// 0xC6E004E4798B2EC7
void _SET_DISABLE_PLAYER_WANTED_LEVEL(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91860",
 "calls": 65,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_DISABLE_PLAYER_WANTED_LEVEL",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_RAIN < SET_RANDOM_WEATHER_TYPE < SET_SNOW < SET_TIME_SCALE < SET_DISABLE_PLAYER_WANTED_LEVEL < SET_CUSTOM_LAW_DISPATCH_RESPONSE < SET_WANTED_LEVEL_DIFFICULTY_FOR_PED < SET_WANTED_LEVEL_FOR_PED < SET_WANTED_SUPPRESSED; "
}
```
