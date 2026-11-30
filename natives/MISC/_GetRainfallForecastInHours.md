---
ns: MISC
confidence: rage.tools exe-ghidra-medium
---
## _GET_RAINFALL_FORECAST_IN_HOURS

```c
// 0x549A950E5103428F
float _GET_RAINFALL_FORECAST_IN_HOURS(float hours);
```

## Parameters
* **hours**:

## Return value

## Research
```json
{
 "rva": "0x03E87110",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "hours -> picks the weather types at clock + hours*3600 (shared with _GET_WEATHER_FORECAST) and interpolates a per-type value, -1 when unknown; story tries 24/48/72/96 h after GET_RAIN_LEVEL and acts when <= 0.",
 "estimate": "MISC::_GET_RAINFALL_FORECAST_IN_HOURS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 1443444f0(hours): 142370e40 picks the weather types at that time offset, 144344230 interpolates -> float; script tries 24/48/72/96 h before SET_RAIN(0); GET_RAIN_LEVEL_x is ruled out because it would sort before GET_RAIN_LEVEL"
}
```
