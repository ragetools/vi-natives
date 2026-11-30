---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_TOTAL_PATH_LENGTH_OF_OBJECT

```c
// 0xA080DE528DD57632
float _GET_TOTAL_PATH_LENGTH_OF_OBJECT(Object p0);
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
 "estimate_evidence": "Object -> component 0x1a ring buffer of 0x80-byte points (+0xcb8 data, +0xcc0 start, +0xcc8 count); returns +4 of the last point (cumulative distance); the script feeds it to 0xFCE6 to get a point along the path."
}
```
