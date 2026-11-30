---
ns: PLAYER
aliases: ["_SET_PROTAGONIST_MODE"]
confidence: rage.tools estimate low
---
## _SET_PROTAGONIST_RELATIONSHIP_CURRENT_LEVEL

```c
// 0x3F29BC097139E9E0
void _SET_PROTAGONIST_RELATIONSHIP_CURRENT_LEVEL(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04508860",
 "calls": 20,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_PROTAGONIST_RELATIONSHIP_CURRENT_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "player manager DAT_14a94b7a8: unless +0x190/+0x191 locked, writes +0x194 = value and clears +0x180; gamemodes sets 0/1/3 per case next to the relationship level, story script compares with the getter 0x079CC8AC first"
}
```
