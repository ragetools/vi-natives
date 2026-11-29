---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_CLEANUP_SCOPE_MODE_EIGHT

```c
// 0x77ED75D81388E968
void _TAG_CLEANUP_SCOPE_MODE_EIGHT(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04465FE0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_CLEANUP_SCOPE_MODE_EIGHT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (scope) -> 144478af0 -> 142a1be40: 142a19690(mgr, scope, flags {0,0,0,0,0,0,8}), the scope job with mode bit 8 only (0x83B0 uses 1, 0xD5CD uses 2); what mode 8 does is unread; called after dismissing tags in a safehouse furniture script"
}
```
