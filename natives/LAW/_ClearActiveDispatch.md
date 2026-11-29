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
 "estimate_evidence": "confidence:low: (): 0x143eb8850 calls 0x145c04870(dispatch manager 0x1498f84c0, 1), which resets its state unless already 1; scripts call it at mission start beside perschar ownership calls; sorts before CLEAR_AREA"
}
```
