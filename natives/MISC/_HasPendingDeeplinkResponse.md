---
ns: MISC
aliases: ["_HAS_DEEPLINK_RESPONSE"]
confidence: rage.tools estimate low
---
## _HAS_PENDING_DEEPLINK_RESPONSE

```c
// 0x4772AFEDF55520CC
BOOL _HAS_PENDING_DEEPLINK_RESPONSE();
```

## Return value

## Research
```json
{
 "rva": "0x03CD38A0",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_HAS_PENDING_DEEPLINK_RESPONSE",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns singleton(+8) != 0 (same singleton as 0x2CA5/0x3D57); the site then reads two ints with 0xDDB2E05D1FB0A9F4 and bails when they are -1/0."
}
```
