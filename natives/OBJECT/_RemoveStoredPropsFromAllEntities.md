---
ns: OBJECT
aliases: ["_RESET_ALL_PROP_STORAGE"]
confidence: rage.tools estimate low
---
## _REMOVE_STORED_PROPS_FROM_ALL_ENTITIES

```c
// 0x214E627E7B9B21F8
void _REMOVE_STORED_PROPS_FROM_ALL_ENTITIES(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C16370",
 "calls": 19,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "OBJECT::_REMOVE_STORED_PROPS_FROM_ALL_ENTITIES",
 "estimate_confidence": "low",
 "estimate_evidence": "Walks pool DAT_14aad4598 (entries with +0x2c1 bit 3, entity types 2..4) calling 143bfbba0(entry, bool), which scans the entry's item list; story scripts call it with 1 before an activity or anim scene starts."
}
```
