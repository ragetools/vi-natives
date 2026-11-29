---
ns: MISC
confidence: rage.tools estimate low
---
## _UNLOAD_ALL_PENDING_REQUESTS

```c
// 0xA47B83E466CA7A14
void _UNLOAD_ALL_PENDING_REQUESTS();
```

## Research
```json
{
 "rva": "0x03CD9A00",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_UNLOAD_ALL_PENDING_REQUESTS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): thunk 0x143b2bfe0 zeroes 0x1492e1dbc/0x1492e1db8 and frees array 0x1492e1dc0, the sibling array of A69C in the same module; always called right after A69C; noun is a guess"
}
```
