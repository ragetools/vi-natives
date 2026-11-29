---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_FISH_CAUGHT

```c
// 0x214712413F4F66B0
void _STAT_FISH_CAUGHT(Entity p0, int p1, float p2);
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
 "estimate_evidence": "confidence:low: (entity, int, int) -> 14447cd50: entity via 14526e340 then 143335000 posts message 0xc2; caller shared.story000 right after GET_DISCOVERABLE_NAME_HASH_AND_TYPE_FOR_ENTITY and a record comparison; next message 0xc3 is 0xF43F1E4B (a weight); fish word a guess"
}
```
