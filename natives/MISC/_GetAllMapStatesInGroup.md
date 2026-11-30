---
ns: MISC
aliases: ["GET_CLOSEST_ITEM_INDEX"]
confidence: rage.tools estimate low
---
## _GET_ALL_MAP_STATES_IN_GROUP

```c
// 0x57231A401EEB48B5
Hash _GET_ALL_MAP_STATES_IN_GROUP(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C19150",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_ALL_MAP_STATES_IN_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "Swiss-table lookup by an int key, fills a script array and returns its count; callees shared with map-state natives (_FLUSH_MAP_STATE_REQUESTS); the caller bails when the count is 0. Noun is a guess."
}
```
