---
ns: STREAMING
confidence: rage.tools estimate low
---
## _SET_GLOBAL_LOD_STREAMING_ENABLED

```c
// 0xC23D59A3EE379366
void _SET_GLOBAL_LOD_STREAMING_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044620D0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_SET_GLOBAL_LOD_STREAMING_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (bool): 140caca30 toggles group 0x1478b27d8 by hash 0xA9FEE6FC like 0x576D; gamemodes passes (blocker mask f_24 == 0) whenever the mask changes; wording from the model estimate, unverified"
}
```
