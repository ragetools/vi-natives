---
ns: PLAYER
aliases: ["_GET_RESOURCE_GROUP_COUNT"]
confidence: rage.tools estimate low
---
## _GET_RELATIONSHIP_TIER_COUNT

```c
// 0xEA6D2F94BF0EA4A4
int _GET_RELATIONSHIP_TIER_COUNT(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04501910",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_RELATIONSHIP_TIER_COUNT",
 "estimate_confidence": "low",
 "estimate_evidence": "queries the data registry (SharedBy20) for key and returns its count field; shared.cs loops 0x48C6960883FA7617(key, i, &out) over the result"
}
```
