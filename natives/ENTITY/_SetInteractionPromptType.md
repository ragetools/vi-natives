---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_INTERACTION_PROMPT_TYPE

```c
// 0x44726F38EDF74992
void _SET_INTERACTION_PROMPT_TYPE(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C33F0",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_SET_INTERACTION_PROMPT_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (dynamic entity, hash) -> FUN_145e53200: component 0x21 hash +0xa78 (sibling of 0x21B3's +0x560), called after 0x588B18CE creates components 0x21/0x22 and before 0x7B6D151A(ent, 0/2, ...); literals 0x75BD0EFD/0x8409AB96 chosen by a bool; meaning of the hash unknown"
}
```
