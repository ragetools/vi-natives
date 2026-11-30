---
ns: MISC
aliases: ["IS_POINT_NEAR_VOLUME_LOCK_CENTER"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _IS_POSITION_NEAR_RESERVED_POINT

```c
// 0x4697374685BC247D
BOOL _IS_POSITION_NEAR_RESERVED_POINT(Vector3 coords);
```

## Parameters
* **coords**:

## Return value

## Research
```json
{
 "rva": "0x04A89590",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "143a1dc10: true when the point is within 2 m (dist^2 < 4) of any of three static non-zero points 0x14a49f2d0/f940/ffb0; script passes a tagged vehicle's coords before an anim-scene test. Meaning of the points unknown. | third blind reading agrees: _IS_POSITION_NEAR_TRACKED_POINT"
}
```
