---
ns: ENTITY
confidence: rage.tools estimate low
---
## _BLOCK_ENTITY_CARRY_SLOT

```c
// 0x33CEBBB25F6FBF3B
void _BLOCK_ENTITY_CARRY_SLOT(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C05D10",
 "calls": 50,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "ENTITY::_BLOCK_ENTITY_CARRY_SLOT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (CDynamicEntity, hash) -> 141980e40(ent,hash,1) -> 1440b7f00: stores the hash in a free one of 3 slots at component 0x21 +0x948/+0x960/+0x978 (flag 0 clears it: sibling 0x242E33FEE038FB77 at 0x3c17ce0; B5E6 clears all). Scripts pass human_left_hand/human_right_hand right after TASK_CARRIABLE(ped,...,human_duffle_back). Verb is a guess: the remover sorts after UNREGISTER_*, so it is"
}
```
