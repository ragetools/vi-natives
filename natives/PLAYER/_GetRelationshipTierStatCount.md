---
ns: PLAYER
aliases: ["_GET_RESOURCE_ITEM_COUNT"]
confidence: rage.tools estimate low
---
## _GET_RELATIONSHIP_TIER_STAT_COUNT

```c
// 0x96151F28F799DF19
int _GET_RELATIONSHIP_TIER_STAT_COUNT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x045019D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_RELATIONSHIP_TIER_STAT_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_142b325d0 finds record group then sub-entry item (stride 0x40) in the registry and returns its count +4; shared.cs loops 0x1F92EB6E86D71533 and 0x7BD20023 over it"
}
```
