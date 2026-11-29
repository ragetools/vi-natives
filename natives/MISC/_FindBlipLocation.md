---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _FIND_BLIP_LOCATION

```c
// 0xF57F32D06A5B1F7F
int _FIND_BLIP_LOCATION(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD0560",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(blip) -> location hash: FUN_142f6a7c0(&out, blip, &tmp, 0) returns the location whose blip list holds the blip; scripts call it after DOES_BLIP_EXIST and test the result with 0xD1BB (location flag); bracket _EVALUATE_EASING_CURVE.._FIND_CLOSEST_LOCATION_OF_TYPE"
}
```
