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
 "estimate_evidence": "(64-bit handle) -> 141ab1580 lookup != 0: search of pool DAT_14712b5f0 for the record with this key, the pool 0x1901 creates and 0xA199 updates. Scripts call 0xA199(h, coords, direction, 37.0, 0.1, 5.0) only while it is true."
}
```
