---
ns: GRAPHICS
aliases: ["_GET_MOVABLE_LIGHT_BRIGHTNESS_SCALE"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_LIGHT_AREA_WIDTH

```c
// 0xB2CAE6886EA68034
float _GET_MANAGED_LIGHT_AREA_WIDTH(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500090",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_MANAGED_LIGHT_AREA_WIDTH",
 "estimate_confidence": "low",
 "estimate_evidence": "light record +0x5C float, the twin of +0x58 (0x0C1B); shown *100 for light type 2 and multiplied into the intensity with it"
}
```
