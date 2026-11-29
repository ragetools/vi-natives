---
ns: MISC
confidence: rage.tools estimate low
---
## _ENABLE_WEATHER_PRESET

```c
// 0x393BEE86D6E94CF2
void _ENABLE_WEATHER_PRESET(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E84000",
 "calls": 48,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_ENABLE_WEATHER_PRESET",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: handler is an empty stub (lock only, argument unused); scripts pass weather-like hashes (0x54A69840, 0xE72679D5...) beside SET_WEATHER_TYPE, SET_RAIN, _SET_WEATHER_TYPE_FROZEN; the name only respects the bracket (after 0x99AD, before 0x28C0)"
}
```
