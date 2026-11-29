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
 "estimate_evidence": "confidence:low: returns float DAT_14ab49510, which the renderer copies into shader globals (14545bfa0 -> 0x14849289c); vehicletip gives dry-road tips at <=0.2 and story checks it with GET_RAIN_LEVEL <=0.05"
}
```
