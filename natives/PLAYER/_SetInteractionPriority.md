---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_INTERACTION_PRIORITY

```c
// 0xD4F9C2B334B25C21
void _SET_INTERACTION_PRIORITY(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045078C0",
 "calls": 104,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_INTERACTION_PRIORITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction, int 0..10) FUN_1420f4870 queues command vtable 0x146625C60 on the class-0xD5CBB7E8 object; noun aligned with the shipped INTERACTION family, field meaning a guess"
}
```
