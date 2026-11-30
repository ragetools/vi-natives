---
ns: GRAPHICS
confidence: rage.tools exe-ghidra-adjudicated
---
## _START_SCRIPT_TRAIL_DECALS

```c
// 0x08FF8E6019BAF963
void _START_SCRIPT_TRAIL_DECALS(float width);
```

## Parameters
* **width**:

## Research
```json
{
 "rva": "0x03C17130",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "143c22d30 looks up decal type 0x1DFEF7EF and starts a trail through the START_PETROL_TRAIL_DECALS core (1439d2510) with the float; bridgejumpers calls it (3.0) before walking waypoint-recording points. | adjudicated (A)"
}
```
