---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CURRENT_WEATHER_FORECAST_DAY

```c
// 0xA830EBBC8EF3BBB2
int _GET_CURRENT_WEATHER_FORECAST_DAY();
```

## Return value

## Research
```json
{
 "rva": "0x03E85120",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_CURRENT_WEATHER_FORECAST_DAY",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns int global 14ab46140. Story script passes A830()+N to the cloud/forecast override after checking rain N*24 hours ahead with 549A."
}
```
