---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_GET_NODE_DATA

```c
// 0xA84D8DCE8C50DBB3
BOOL _TAG_GET_NODE_DATA(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04466C30",
 "calls": 4309,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "SCRIPT::_TAG_GET_NODE_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "(tag,scope,&out): 141adaca0 (shared with _TAG_GET_TRANSFORM) copies a 48-byte record whose first cells are a position, returns found; same shape as _TAG_GET_VEHICLE_DATA. Noun a guess from sort order."
}
```
