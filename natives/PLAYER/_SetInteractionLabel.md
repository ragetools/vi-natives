---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_INTERACTION_LABEL

```c
// 0xDA932CAEE92F54FB
void _SET_INTERACTION_LABEL(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045077B0",
 "calls": 209,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_SET_INTERACTION_LABEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low,order: (interaction, string) queues command vtable 0x146625A50 with the copied text on the class-0xD5CBB7E8 object; renamed from ACTION_PROMPT to the shipped noun (_REGISTER_STANDALONE_INTERACTION and _REGISTER_INTERACTION_ON_TRIGGERED act on this class); field meaning still a guess, and SET_INTERACTION_* sorts before the listing-guess lower neighbour _SET_PED_SHOULD_IGNORE_AVOIDANC"
}
```
