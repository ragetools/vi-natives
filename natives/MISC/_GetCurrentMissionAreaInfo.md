---
ns: MISC
aliases: ["GET_COLLECTIBLE_ITEM_INFO"]
confidence: rage.tools estimate low
---
## _GET_CURRENT_MISSION_AREA_INFO

```c
// 0xA427E8865CE9C046
BOOL _GET_CURRENT_MISSION_AREA_INFO(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044FEF00",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_CURRENT_MISSION_AREA_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_144518b00: script area lookup FUN_144f1f810, extension of type 0x71 via FUN_144f93d60, fills a 64-byte struct (id, ext fields, index, sorted sub-entry for index); scripts zero 64 bytes then test the bool; noun is a guess"
}
```
