---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _REQUEST_SCREEN_CAPTURE

```c
// 0xC402774945653AA1
void _REQUEST_SCREEN_CAPTURE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C11AE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "GRAPHICS::_REQUEST_SCREEN_CAPTURE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (int) -> 1439d5fa0 -> 1439d5fd0(arg, callback 1439d5fb0); one call; name from the earlier estimate, unverified"
}
```
