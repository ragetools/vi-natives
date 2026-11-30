---
ns: MISC
confidence: rage.tools listing-guess
---
## _GET_FORCED_WEATHER

```c
// 0x0A2C87B322A9F541
void _GET_FORCED_WEATHER(Hash* p0, Hash* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E88890",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_GET_WEATHER_OVERRIDES",
 "estimate_confidence": "low",
 "estimate_evidence": "Writes the weather hashes of two override indices (0x14ab461cc signed, -1 none; 0x14ab461b0, 0xffffffff none) else 0. Layout GetWantedScore<GetWeaponObjectGuid<GetWeatherName*<this<GetWeatherType* rules out GET_FORCED_WEATHER"
}
```
