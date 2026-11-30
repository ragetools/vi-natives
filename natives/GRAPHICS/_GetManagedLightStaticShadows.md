---
ns: GRAPHICS
aliases: ["_GET_LIGHT_RELATIVE_TO_CAMERA"]
confidence: rage.tools estimate low
---
## _GET_MANAGED_LIGHT_STATIC_SHADOWS

```c
// 0xA5D62948F380AB65
BOOL _GET_MANAGED_LIGHT_STATIC_SHADOWS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04500510",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_GET_MANAGED_LIGHT_STATIC_SHADOWS",
 "estimate_confidence": "low",
 "estimate_evidence": "light record byte +0x42; the other half of the three-state editor option with +0x41 (0xC9FF); the anchor named is a guess"
}
```
