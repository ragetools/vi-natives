---
ns: MISC
aliases: ["_SET_FLOW_GROUP_CURRENT"]
confidence: rage.tools estimate low
---
## _SET_FACTION_CURRENT

```c
// 0x94A74E5AE05FE832
void _SET_FACTION_CURRENT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C152B0",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_SET_FACTION_CURRENT",
 "estimate_confidence": "low",
 "estimate_evidence": "Pushes the hash into a lock-free queue at DAT_148568a78; callers pass a group hash right after starting it with C6C5. Noun is a guess."
}
```
