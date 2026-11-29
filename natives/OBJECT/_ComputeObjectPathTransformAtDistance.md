---
ns: OBJECT
confidence: rage.tools estimate low
---
## _COMPUTE_OBJECT_PATH_TRANSFORM_AT_DISTANCE

```c
// 0xFCE6DF4CC56FA9C8
Any _COMPUTE_OBJECT_PATH_TRANSFORM_AT_DISTANCE(Entity p0, float p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value
Returns 10 cells.

## Research
```json
{
 "rva": "0x04C12850",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 10,
 "estimate": "OBJECT::_COMPUTE_OBJECT_PATH_TRANSFORM_AT_DISTANCE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (object, float distance) -> 10 cells: object component 0x1a (144eea0c0); 143b15d80 samples its point ring buffer at the distance and the handler returns an int plus a position and orthonormal axes; the caller steps the distance up to 0xA080's length and tests the ground material at each point; sorts between 0x9969 and _CREATE_MOBILE_PHONE_FOR_PED; what the path is (rope, trail) is "
}
```
