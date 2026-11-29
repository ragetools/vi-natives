---
ns: VOLUME
confidence: rage.tools estimate low
---
## IS_POINT_NEAR_VOLUME_LOCK_CENTER

```c
// 0x4697374685BC247D
BOOL IS_POINT_NEAR_VOLUME_LOCK_CENTER(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89590",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VOLUME::IS_POINT_NEAR_VOLUME_LOCK_CENTER",
 "estimate_confidence": "low",
 "estimate_evidence": "list-signature,confidence:low: (vector) -> 143a1dc10: true if the point is within 2 m (dist^2 < 4.0 at 0x145fc6f88) of any of three static non-zero points 0x14a49f2d0/+0x670/+0x670; the RDR2 name sorts IS_POINT_IN_VOLUME..IS_SEAT_WARP_ONLY and takes a vector, but nothing ties the three points to volume locks (the lock manager DAT_14a4bbff8 is on the heap)"
}
```
