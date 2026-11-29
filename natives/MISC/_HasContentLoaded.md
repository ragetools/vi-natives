---
ns: MISC
confidence: rage.tools estimate low
---
## _HAS_CONTENT_LOADED

```c
// 0xDC063390A9407E47
BOOL _HAS_CONTENT_LOADED();
```

## Return value

## Research
```json
{
 "rva": "0x03CD3720",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "MISC::_HAS_CONTENT_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: byte DAT_1492e0448 +0x61 (manager also read by 142eed590 next to the phone-data owner 142eee1d0); story000 returns -2 while it is false; word guessed"
}
```
