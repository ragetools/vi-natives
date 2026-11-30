---
ns: ENTITY
aliases: ["_SET_POPULATION_TYPE_FOR_ENTITY"]
confidence: rage.tools estimate low
---
## _SET_PURPOSE_HASH_FOR_ENTITY

```c
// 0xB565357909C05D62
void _SET_PURPOSE_HASH_FOR_ENTITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91340",
 "calls": 1043,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_PURPOSE_HASH_FOR_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "14179bb00 resolves the entity, creates component 0x32 on demand (14052a0c0) and stores the hash at its +0x20; pair 0x7694 clears it; 1050 calls set per-character hashes on tagged peds; meaning unread"
}
```
