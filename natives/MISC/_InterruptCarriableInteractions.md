---
ns: MISC
confidence: rage.tools estimate low
---
## _INTERRUPT_CARRIABLE_INTERACTIONS

```c
// 0xE349AAF564B186C4
void _INTERRUPT_CARRIABLE_INTERACTIONS();
```

## Research
```json
{
 "rva": "0x03E89230",
 "calls": 39,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "MISC::_INTERRUPT_CARRIABLE_INTERACTIONS",
 "estimate_confidence": "low",
 "estimate_evidence": "Under lock 0x149c3b600 walks the entity list at 0x149c3b620 and zeroes +0x60 of each entry whose byte +0x69 is clear; called from mission cleanup code. Noun guessed."
}
```
