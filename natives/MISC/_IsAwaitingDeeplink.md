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
 "estimate_evidence": "confidence:low: () -> bool: byte DAT_147bb4f18 +0x10, the flag 0x8085 writes; every site is if (this) 0x8085(false) then if 0xA9D5 0x98CB(true); must sort after the void 8-arg 0xF9D8 and before the IS_<adj>_DOOR tests"
}
```
