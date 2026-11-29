---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_ENTITY_INTERACTION_PROMPT

```c
// 0xB814DD7D7D67D47D
void _SET_ENTITY_INTERACTION_PROMPT(Entity p0, int p1, unsigned int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C140D0",
 "calls": 16,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_ENTITY_INTERACTION_PROMPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, slot<4, hash): FUN_141b398a0 stores the hash per slot on component 0x22 (created with FUN_14052a0c0 type 0x22); script config field f_40; literals 0xD5BA75F7, 0xAFCECBC3 unresolved; PROMPT is a guess"
}
```
