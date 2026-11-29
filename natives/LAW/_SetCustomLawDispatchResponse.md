---
ns: LAW
confidence: rage.tools estimate medium
---
## _SET_CUSTOM_LAW_DISPATCH_RESPONSE

```c
// 0x668D3D67FF63065D
void _SET_CUSTOM_LAW_DISPATCH_RESPONSE(Entity p0, unsigned int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E91B50",
 "calls": 252,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "LAW::_SET_CUSTOM_LAW_DISPATCH_RESPONSE",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_RANDOM_WEATHER_TYPE < SET_SNOW < SET_TIME_SCALE < SET_DISABLE_PLAYER_WANTED_LEVEL < SET_CUSTOM_LAW_DISPATCH_RESPONSE < SET_WANTED_LEVEL_DIFFICULTY_FOR_PED < SET_WANTED_LEVEL_FOR_PED < SET_WANTED_SUPPRESSED < SET_WEATHER_SEASON_DAY; "
}
```
