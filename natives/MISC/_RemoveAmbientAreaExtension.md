---
ns: MISC
confidence: rage.tools estimate low
---
## _REMOVE_AMBIENT_AREA_EXTENSION

```c
// 0x33E6427C2AD626D6
void _REMOVE_AMBIENT_AREA_EXTENSION(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045054B0",
 "calls": 63,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_REMOVE_AMBIENT_AREA_EXTENSION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script area id): FUN_144513630 resolves the area (FUN_1413975d0), finds extension type 5 (FUN_144f93d60) and, when its byte +0x88 == 1, unlinks it from the area list, destroys it and refreshes the area (FUN_140f139d0); scripts call it on _0x2C024B662D58A645 areas before _RESET_VOLUME_FLAG(area,6); what type 5 holds is unknown; sorts before _REMOVE_AMBIENT_AVOIDANCE_RESTRICTION"
}
```
