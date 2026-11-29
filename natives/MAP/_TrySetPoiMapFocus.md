---
ns: MAP
confidence: rage.tools estimate low
---
## _TRY_SET_POI_MAP_FOCUS

```c
// 0x34F5EF7DD059B814
BOOL _TRY_SET_POI_MAP_FOCUS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E92ED0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MAP::_TRY_SET_POI_MAP_FOCUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> bool: thunk to 142b17fa0, which writes the manager DAT_1498f80b8; scripts call it with literal hashes before _SET_PAUSEMAP_COORDS_WITH_RADIUS"
}
```
