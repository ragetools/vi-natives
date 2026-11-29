---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _IS_SCRIPTED_SPOT_LIGHT_VALID

```c
// 0x17DD3CABB194332B
BOOL _IS_SCRIPTED_SPOT_LIGHT_VALID(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0EE90",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "GRAPHICS::_IS_SCRIPTED_SPOT_LIGHT_VALID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (64-bit key) -> FUN_141ab1580(key) != 0: linear search of pool DAT_14712b5f0 for a record whose +0xc18 == key (same pool and key as 0x1901 create / 0xCA35 config / 0xA199 update); scripts test it before calling 0xA199 / 0x2FAD and recreate with 0x1901 when false; noun follows the wave-3 reading of 0xA199 (light template +0x470), disputed (raycast cone / streaming frustum)"
}
```
