---
ns: STREAMING
confidence: rage.tools estimate low
---
## _DELETE_STREAMING_FRUSTUM_AFTER_TIME

```c
// 0x08E7C6BC9F842D48
void _DELETE_STREAMING_FRUSTUM_AFTER_TIME(Any* p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C07040",
 "calls": 11,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STREAMING::_DELETE_STREAMING_FRUSTUM_AFTER_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (&handle, seconds) -> 143c35330: same pool as CA35/B1F9; sets lifetime min(s,60)*1000 ms, marks auto-release (+0x4b=1), zeroes the script handle. Literals 3..60 s right after creation by 0x1901"
}
```
