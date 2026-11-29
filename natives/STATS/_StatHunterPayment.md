---
ns: STATS
confidence: rage.tools estimate low
---
## _STAT_HUNTER_PAYMENT

```c
// 0x0D26F145E9363803
void _STAT_HUNTER_PAYMENT(Entity p0, Entity p1, Any p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x04463C00",
 "calls": 2,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "STATS::_STAT_HUNTER_PAYMENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity, entity, int64, int) -> 14447ca90 (14526e340, 14332b840, 14447cb40 shared with 0x64582A4F); callers pass two entities and an amount (500), followed by the same 0xF16FCDE3 code; guess"
}
```
