---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _GET_RECT_LIGHT_HORIZONTAL_ANGLE

```c
// 0xEF7E0783BE5A240B
float _GET_RECT_LIGHT_HORIZONTAL_ANGLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x045016F0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_RECT_LIGHT_HORIZONTAL_ANGLE",
 "estimate_confidence": "low",
 "estimate_evidence": "light record (stride 0x90, DAT_14a02d000+0x28) float +0x68 times deg-to-rad; gamemodes shows it x57.2958 only for light type 3"
}
```
