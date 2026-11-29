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
 "estimate_evidence": "confidence:low: (float): DAT_149e6ffdc = f; the only reader 1411a8c00 multiplies the frame delta by it before stepping 1411a9050/1411aa610 (an environment update beside the weather cores); the script sets 1.0 and 0 around a postfx; the subsystem is not proven to be weather",
 "scripthook_vi_guess": "WATER_OVERRIDE_SET_STRENGTH",
 "scripthook_vi_confidence": "inferred-medium"
}
```
