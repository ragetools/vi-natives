---
ns: MISC
confidence: rage.tools estimate low
---
## _IS_AWAITING_DEEPLINK

```c
// 0x3D5707022479A126
BOOL _IS_AWAITING_DEEPLINK();
```

## Return value

## Research
```json
{
 "rva": "0x03CD3970",
 "calls": 7,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_IS_AWAITING_DEEPLINK",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns byte singleton+0x10 (same singleton as 0x4772/0x2CA5); every site is if (this) 0x8085(false), so a pending flag that 0x8085 clears. Noun from earlier analysis."
}
```
