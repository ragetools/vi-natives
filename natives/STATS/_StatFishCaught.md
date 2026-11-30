---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_FISH_CAUGHT

```c
// 0x214712413F4F66B0
void _STAT_FISH_CAUGHT(Ped p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04463730",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "STATS::_STAT_FISH_CAUGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the entity (2 cells), takes its discoverable record (14332b840) and posts message 0xc2 (143334fd0); one shared.story000 caller right after GET_DISCOVERABLE_NAME_HASH_AND_TYPE_FOR_ENTITY; noun guessed"
}
```
