---
ns: ENTITY
confidence: rage.tools estimate low
---
## _CLEAR_ENTITY_INTERACTION_PROMPT

```c
// 0xD92FEE40335611E3
void _CLEAR_ENTITY_INTERACTION_PROMPT(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C06280",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_CLEAR_ENTITY_INTERACTION_PROMPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, slot<4) -> 145854d40: zeroes +0x38+slot*4 of the +0x1e0 block; shared cleanup clears config field f_40 here, which setup sets with B814 (wave-3 _SET_ENTITY_INTERACTION_PROMPT); also called with slot 2 before TASK_CARRIABLE; noun inherited"
}
```
