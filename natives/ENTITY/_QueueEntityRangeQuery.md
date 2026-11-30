---
ns: ENTITY
aliases: ["_QUERY_SCREEN_MAP_ENTITY"]
confidence: rage.tools estimate low
---
## _QUEUE_ENTITY_RANGE_QUERY

```c
// 0xE0FCB7D6D18D9593
int _QUEUE_ENTITY_RANGE_QUERY(int p0, int p1, int p2, float p3, float p4, BOOL p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03C10090",
 "calls": 4,
 "arg_cells": 6,
 "return_cells": 1,
 "estimate": "ENTITY::_QUEUE_ENTITY_RANGE_QUERY",
 "estimate_confidence": "low",
 "estimate_evidence": "fills a slot record from the bink slot table (143a1ad40) and creates an object for it (shared with _SET_BINK_MOVIE_FROM_HASH), returns handle or -1; scripts pass the bink movie handle and 1000.0/FLT_MAX range"
}
```
