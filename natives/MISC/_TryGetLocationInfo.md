---
ns: MISC
aliases: ["_TRY_GET_POI_INFO"]
confidence: rage.tools estimate low
---
## _TRY_GET_LOCATION_INFO

```c
// 0xE303B820846F6E53
BOOL _TRY_GET_LOCATION_INFO(int p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E92C70",
 "calls": 6,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_LOCATION_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "Checks the calling script context, then map 0x1498F8200 keyed by the id and fills an out struct; scripts fall back to a default hash on failure and test IS_AUDIO_SCENE_ACTIVE on a field of the result."
}
```
