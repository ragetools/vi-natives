---
ns: ENTITY
confidence: rage.tools estimate low
---
## _SET_INTERACTION_PROMPT_TYPE

```c
// 0x44726F38EDF74992
void _SET_INTERACTION_PROMPT_TYPE(Entity p0, Hash p1);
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
 "estimate_evidence": "Dynamic entity component 0x21 int +0xa78 = hash (0 clears), sibling of 0x21B3's +0x560; called after _REGISTER_LOOTABLE_ENTITY with a hash, before setting interaction flags"
}
```
