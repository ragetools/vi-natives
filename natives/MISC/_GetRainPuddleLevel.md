---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_RAIN_PUDDLE_LEVEL

```c
// 0xDBF781FADEF18E60
float _GET_RAIN_PUDDLE_LEVEL();
```

## Return value

## Research
```json
{
 "rva": "0x03E870B0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_GET_RAIN_PUDDLE_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "returns float global 14ab49510 that the renderer copies into shader globals; vehicletip gives dry-road tips when <= 0.2, story requires both GET_RAIN_LEVEL and it <= 0.05 (ground wetness). GET_RANDOM_EVENT_FLAG does not fit."
}
```
