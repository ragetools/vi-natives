---
ns: LAW
confidence: rage.tools estimate low
---
## _CLEAR_ACTIVE_DISPATCH

```c
// 0xF5035A70634ED585
void _CLEAR_ACTIVE_DISPATCH();
```

## Research
```json
{
 "rva": "0x03E82EC0",
 "calls": 5,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "LAW::_CLEAR_ACTIVE_DISPATCH",
 "estimate_confidence": "low",
 "estimate_evidence": "() resets manager 0x1498f84c0: zeroes its state words and clears its two hash sets, clearing bit 0 of +0xc18 of an object when state was 1; called on race timers and before SET_TIME_SCALE"
}
```
