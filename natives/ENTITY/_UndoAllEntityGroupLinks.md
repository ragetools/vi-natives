---
ns: ENTITY
aliases: ["_UNLOAD_ALL_PENDING_ASSETS"]
confidence: rage.tools estimate low
---
## _UNDO_ALL_ENTITY_GROUP_LINKS

```c
// 0xA69C6CB4B1160F03
void _UNDO_ALL_ENTITY_GROUP_LINKS();
```

## Research
```json
{
 "rva": "0x03CD99C0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "ENTITY::_UNDO_ALL_ENTITY_GROUP_LINKS",
 "estimate_confidence": "low",
 "estimate_evidence": "(): under lock 0x1492e1d50 releases every id of array 0x1492e1db0 through 0x143b2af00 (detaches from entities), frees the array and marks 0x1492e1d70; called with A47B on cleanup. Noun is a guess."
}
```
