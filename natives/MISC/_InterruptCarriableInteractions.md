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
 "estimate_evidence": "confidence:low: () -> void: under lock 0x149c3b600 walks the entity list 0x149c3b620 (count word +0x28) and zeroes +0x60 of each entry whose byte +0x69 is clear; the list is keyed by entity (14183afc0); callers sit beside TASK_CARRIABLE and SET_LOOTING_FLAG; meaning of +0x60 is a guess"
}
```
