---
ns: WATER
aliases: ["_ADD_AMBIENT_DISTURBANCE_AREA"]
confidence: rage.tools estimate low
---
## _ADD_FISHING_HOTSPOT

```c
// 0x0DFE90FD03F21411
Hash _ADD_FISHING_HOTSPOT(int p0, Any p1, Any p2, Any p3, Any p4, Entity p5);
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
 "rva": "0x04A7E310",
 "calls": 1,
 "arg_cells": 7,
 "return_cells": 1,
 "estimate": "WATER::_ADD_FISHING_HOTSPOT",
 "estimate_confidence": "low",
 "estimate_evidence": "(7-cell struct: type, prop position, 1.0 and 6.0 at +0x1c/+0x20) -> id: copies it, gives it ++147c820f0 (id helper shared with _ADD_BOUNDS_TO_AGGREGATE_VOLUME) and appends to a 0x80-byte array; only hightechfishing calls it"
}
```
