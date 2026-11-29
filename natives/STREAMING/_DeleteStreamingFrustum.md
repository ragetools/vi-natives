---
ns: STREAMING
confidence: rage.tools estimate low
---
## _DELETE_STREAMING_FRUSTUM

```c
// 0xB1F9F3E4F917063E
void _DELETE_STREAMING_FRUSTUM(Any* p0);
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
 "estimate": "STREAMING::_DELETE_STREAMING_FRUSTUM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&handle) -> 145c8eb00: pool lookup 141ab1580, release 1401da720, zeroes the handle; scripts call it on stored handles in cleanup. Sorts after 08E7 (\"_AFTER_TIME\" < end)"
}
```
