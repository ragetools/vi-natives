---
ns: STREAMING
aliases: ["_DELETE_STREAMING_FRUSTUM_AFTER_TIME"]
confidence: rage.tools estimate low
---
## _DELETE_FOCUS_FRUSTUM_AFTER_TIME

```c
// 0x08E7C6BC9F842D48
void _DELETE_FOCUS_FRUSTUM_AFTER_TIME(Any* p0, float p1);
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
 "estimate": "STREAMING::_DELETE_FOCUS_FRUSTUM_AFTER_TIME",
 "estimate_confidence": "low",
 "estimate_evidence": "same pool as CA35/B1F9: sets lifetime min(s,60)*1000 ms (+0), marks auto-release (+0x4b = 1) and zeroes the script handle; scripts call it right after creating/configuring with 3..60 s"
}
```
