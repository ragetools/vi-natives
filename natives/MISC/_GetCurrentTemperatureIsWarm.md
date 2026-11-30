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
 "estimate_evidence": "Returns weather float 14ab49f68 > 0; siblings 4022 (<0) and 8633 (==0). Scripts pick warm-weather lines on it and only close a convertible roof when it is false."
}
```
