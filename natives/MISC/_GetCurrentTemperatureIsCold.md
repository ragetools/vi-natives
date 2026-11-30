---
ns: MISC
aliases: ["_GET_CURRENT_WEATHER_IS_BLENDING"]
confidence: rage.tools estimate low
---
## _GET_CURRENT_TEMPERATURE_IS_COLD

```c
// 0x40221393C9671267
BOOL _GET_CURRENT_TEMPERATURE_IS_COLD();
```

## Return value

## Research
```json
{
 "rva": "0x03E85030",
 "calls": 18,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_CURRENT_TEMPERATURE_IS_COLD",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns weather float 14ab49f68 < 0; siblings 8633 (== 0) and 9587 (> 0). Scripts treat (<0 or ==0) with a value < 22 as cool weather and gate ambient lines on it."
}
```
