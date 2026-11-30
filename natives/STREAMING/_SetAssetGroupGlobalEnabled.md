---
ns: STREAMING
aliases: ["_SET_GLOBAL_LOD_STREAMING_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_ASSET_GROUP_GLOBAL_ENABLED

```c
// 0xC23D59A3EE379366
void _SET_ASSET_GROUP_GLOBAL_ENABLED(BOOL p0);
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
 "estimate": "STREAMING::_SET_ASSET_GROUP_GLOBAL_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "Same toggle as 0x576D on group 1478b27d8 (hash 0xA9FEE6FC) via 140caca30; gamemodes passes (blocker mask == 0) whenever the mask changes; group noun guessed"
}
```
