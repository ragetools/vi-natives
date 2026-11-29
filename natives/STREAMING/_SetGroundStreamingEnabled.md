---
ns: STREAMING
confidence: rage.tools estimate low
---
## _SET_GROUND_STREAMING_ENABLED

```c
// 0xA53751F6BC7AAB90
void _SET_GROUND_STREAMING_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04462120",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_SET_GROUND_STREAMING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): 140cacaf0 toggles group 0x1478b27e8 by hash 0x3E48D700 like 0x576D; gamemodes sets it from mask bit 4; the three groups are made together in 141e3d620; wording from the model estimate, unverified"
}
```
