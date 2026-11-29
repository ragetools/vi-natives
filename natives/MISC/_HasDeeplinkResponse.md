---
ns: MISC
confidence: rage.tools estimate low
---
## _HAS_DEEPLINK_RESPONSE

```c
// 0x4772AFEDF55520CC
BOOL _HAS_DEEPLINK_RESPONSE();
```

## Return value

## Research
```json
{
 "rva": "0x03CD38A0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_HAS_DEEPLINK_RESPONSE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: singleton DAT_147bb4f18 +8 != 0; scripts then read 0xDDB2E05D1FB0A9F4(&a,&b) (the [0] object's two ints); noun as 0x2CA5"
}
```
