---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _RESTORE_SCRIPT_RENDER_DEFAULTS

```c
// 0x453A5B27FB788D81
void _RESTORE_SCRIPT_RENDER_DEFAULTS();
```

## Research
```json
{
 "rva": "0x03C12050",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "GRAPHICS::_RESTORE_SCRIPT_RENDER_DEFAULTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> thunk 1428ebd10: zeroes DAT_147b9444c/50/54 and copies the defaults DAT_147b94458/5c into DAT_147b94444/48; meaning of the values unread"
}
```
