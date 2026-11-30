---
ns: STREAMING
aliases: ["_DELETE_STREAMING_FRUSTUM"]
confidence: rage.tools estimate low
---
## _DELETE_FOCUS_FRUSTUM

```c
// 0xB1F9F3E4F917063E
void _DELETE_FOCUS_FRUSTUM(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C07090",
 "calls": 39,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "STREAMING::_DELETE_FOCUS_FRUSTUM",
 "estimate_confidence": "low",
 "estimate_evidence": "pool lookup 141ab1580, release 1401da720 (frees the streaming request, id +0xc18) and zeroes the handle; scripts call it on stored handles in cleanup next to CLEAR_HD_AREA"
}
```
