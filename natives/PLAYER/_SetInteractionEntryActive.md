---
ns: PLAYER
aliases: ["_SET_DATA_RECORD_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_INTERACTION_ENTRY_ACTIVE

```c
// 0x8D5494F147225499
void _SET_INTERACTION_ENTRY_ACTIVE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04506350",
 "calls": 120,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_INTERACTION_ENTRY_ACTIVE",
 "estimate_confidence": "low",
 "estimate_evidence": "(id, bool): under lock, binary-searches the 0x130-byte records of 0x149e44d98 (made by _REGISTER_TRACKED_DATA_RECORD from an entity or coords and radius) and writes the bool at +0x94; scripts toggle their stored id"
}
```
