---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_WEATHER_DESCRIPTION

```c
// 0x12BE9A65F39CEAC2
Any _GET_WEATHER_DESCRIPTION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E88700",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_WEATHER_DESCRIPTION",
 "estimate_confidence": "low",
 "estimate_evidence": "Maps the weather type hash to its index in the weather table (0x38 stride), returns the 64-bit label at UI record +0x30 -> +0x18; gamemodes stores it in a weather UI binding field. Exact noun guessed."
}
```
