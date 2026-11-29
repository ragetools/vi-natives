---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_TOTAL_PATH_LENGTH_OF_OBJECT

```c
// 0xA080DE528DD57632
float _GET_TOTAL_PATH_LENGTH_OF_OBJECT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13DD0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_TOTAL_PATH_LENGTH_OF_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: object -> float: object component 0x1a (144eea0c0) ring buffer of 0x80-byte points (+0xcb8 data, +0xcc0 start, +0xcc8 count), returns +4 of the last point (a cumulative distance); its only caller feeds it to 0xFCE6 as the end distance; between GET_TIME_DIFFERENCE and wave-3 0x3B22 / HAS_OBJECT_BEEN_BROKEN"
}
```
