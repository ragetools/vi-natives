---
ns: MISC
aliases: ["WATER_OVERRIDE_SET_STRENGTH"]
confidence: rage.tools estimate low
---
## _SET_WEATHER_TIME_SCALE

```c
// 0x4D39395F74FBE457
void _SET_WEATHER_TIME_SCALE(float p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91F70",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_WEATHER_TIME_SCALE",
 "estimate_confidence": "low",
 "estimate_evidence": "Stores the float at 0x149e6ffdc, which the environment/weather update multiplies the frame delta by; gamemodes sets 1.0 then 0 around a mode. Sits between _SET_WEATHER_SEASON and _SET_WEATHER_TYPE_FROZEN.",
 "scripthook_vi_guess": "WATER_OVERRIDE_SET_STRENGTH",
 "scripthook_vi_confidence": "inferred-medium"
}
```
