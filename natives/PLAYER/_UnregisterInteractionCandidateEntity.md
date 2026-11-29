---
ns: PLAYER
confidence: rage.tools estimate low
---
## _UNREGISTER_INTERACTION_CANDIDATE_ENTITY

```c
// 0x4940038CC22DA48C
BOOL _UNREGISTER_INTERACTION_CANDIDATE_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x0450A670",
 "calls": 5,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "PLAYER::_UNREGISTER_INTERACTION_CANDIDATE_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (entity CEntity) -> bool via FUN_14450d220: component FUN_145324240(entity), queries DAT_14aad5eb0 (+0x68) on +0xf0 and then FUN_140a54d90, each through vfunc +0xa8 with id 0x3C and the component's +0x6c; called right after _UNREGISTER_INTERACTION_ON_TRIGGERED and _UNREGISTER_STANDALONE_INTERACTION on the interaction's entity; meaning of 0x3C unread"
}
```
