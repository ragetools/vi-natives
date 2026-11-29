---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_CURRENT_TEMPERATURE_IS_WARM

```c
// 0x95870E1A0ED5FA36
BOOL _GET_CURRENT_TEMPERATURE_IS_WARM();
```

## Return value

## Research
```json
{
 "rva": "0x03E850D0",
 "calls": 7,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_CURRENT_TEMPERATURE_IS_WARM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 14179c800: weather float 0x14ab49f68 > 0; script uses it with rain<0.01, snow<0.01, wind<=10 and 08:00-18:00 for warm-weather lines"
}
```
