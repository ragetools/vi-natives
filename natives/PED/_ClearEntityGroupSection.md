---
ns: PED
aliases: ["_ENABLE_AI_GROUP_SECTION"]
confidence: rage.tools estimate low
---
## _CLEAR_ENTITY_GROUP_SECTION

```c
// 0xBD6EFF58FEBCBE8E
void _CLEAR_ENTITY_GROUP_SECTION(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF2A40",
 "calls": 1909,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_CLEAR_ENTITY_GROUP_SECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "On the object from 0x9E92 resets section n<4 (0x290 records at +0x1E0) to its default hash 0x82CD457E and reapplies; scripts call it with 0 right after creating it and adding the player ped."
}
```
