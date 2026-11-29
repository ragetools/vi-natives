---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_SUPPRESSED_CONTENT_LOCATION

```c
// 0x29517EB3D1233D86
BOOL _IS_SUPPRESSED_CONTENT_LOCATION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD4B80",
 "calls": 5,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_IS_SUPPRESSED_CONTENT_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (location hash) -> bool: content-location record (142f04fe0) byte +0x10 bit 1; shared.cs only processes locations where it is false; flag meaning not identified"
}
```
