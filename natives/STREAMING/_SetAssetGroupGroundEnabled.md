---
ns: STREAMING
aliases: ["_SET_GROUND_STREAMING_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_ASSET_GROUP_GROUND_ENABLED

```c
// 0xA53751F6BC7AAB90
void _SET_ASSET_GROUP_GROUND_ENABLED(BOOL p0);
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
 "estimate": "STREAMING::_SET_ASSET_GROUP_GROUND_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Same toggle as 0x576D on group 1478b27e8 (hash 0x3E48D700) via 140cacaf0; gamemodes drives it from mask bit 4 next to 0x576D; the three groups are created together in 141e3d620; group noun guessed"
}
```
