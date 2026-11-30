---
ns: LAW
aliases: ["_FACTION_SET_STATE"]
confidence: rage.tools estimate low
---
## _FACTION_ADD_EVENT

```c
// 0xA1CFFEF1A3F42846
void _FACTION_ADD_EVENT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04468D20",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_FACTION_ADD_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "(faction hash, int) -> 143335a90 takes an object from pool 0x148568a78, builds it with (faction, value) (14332e8c0) and pushes it on the game data queue +0x1400 (count +0x2008 < 256); script passes a hash checked with _IS_FACTION_OF_TYPE(h, 2) first"
}
```
