---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _GET_LOCATION_BLIP_COORDS

```c
// 0x47BC079321F54746
Entity _GET_LOCATION_BLIP_COORDS(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD2420",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "(location, index) -> Vector3: FUN_142f6a0d0 looks the location up (FUN_142f04fe0), takes blip index from its list +0x4c/+0x50, returns the live blip position +0xd0 when the blip exists, else the stored point; bracket after GET_IS_VEHICLE*, before GET_MILLISECONDS_PER_GAME_MINUTE"
}
```
