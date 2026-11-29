---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _REQUEST_VFX_FLUSH

```c
// 0x96C64CAEA84EF45C
void _REQUEST_VFX_FLUSH();
```

## Research
```json
{
 "rva": "0x03C11B30",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "GRAPHICS::_REQUEST_VFX_FLUSH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> 1428c0ca0 posts command 8 with no data to the 1428b store queue (142878860, 142895d80); one call; name from the earlier estimate"
}
```
