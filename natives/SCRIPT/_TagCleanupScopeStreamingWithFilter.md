---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_CLEANUP_SCOPE_STREAMING_WITH_FILTER

```c
// 0xDC8F68C62E75DBC2
void _TAG_CLEANUP_SCOPE_STREAMING_WITH_FILTER(int p0, Any p1, Any p2, Any p3, Any p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x04466100",
 "calls": 61,
 "arg_cells": 5,
 "return_cells": 0,
 "evidence": "(scope, filter) -> 144478240: builds the std::function filter (144478460/600/6d0, as 0xF656) and calls 141c98ca0, the core of 0xD5CD _TAG_CLEANUP_SCOPE_STREAMING (next handler); noun inherited from D5CD's guess"
}
```
