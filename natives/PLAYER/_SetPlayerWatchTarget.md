---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PLAYER_WATCH_TARGET

```c
// 0xDE0658B8A0336CC0
void _SET_PLAYER_WATCH_TARGET(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04508680",
 "calls": 9,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PLAYER_WATCH_TARGET",
 "estimate_confidence": "low",
 "estimate_evidence": "builds a target from a {type, entity, coords} struct (1 = entity, 2/3 = coords) and stores it in the registry record of id (0x130-byte table, binary search); scripts pass an id held by a helper object before task sequences"
}
```
