---
ns: MISC
aliases: ["_SET_EVENT_GROUP_SUBJECT_CHARACTERS"]
confidence: rage.tools estimate low
---
## _SET_EVENT_FACTION_CHARACTER_FLAGS

```c
// 0xFC0CDB7461436D3E
void _SET_EVENT_FACTION_CHARACTER_FLAGS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C15030",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_EVENT_FACTION_CHARACTER_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "Same group record, byte +8; scripts OR 1 (jason) / 2 (lucia) from _GET_PLAYER_CHARACTER_HASH / partner hash and pass the mask."
}
```
