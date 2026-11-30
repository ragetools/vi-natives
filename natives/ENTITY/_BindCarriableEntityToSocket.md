---
ns: ENTITY
aliases: ["_BLOCK_ENTITY_CARRY_SLOT"]
confidence: rage.tools estimate low
---
## _BIND_CARRIABLE_ENTITY_TO_SOCKET

```c
// 0x33CEBBB25F6FBF3B
void _BIND_CARRIABLE_ENTITY_TO_SOCKET(Entity p0, Hash p1);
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
 "estimate": "ENTITY::_BIND_CARRIABLE_ENTITY_TO_SOCKET",
 "estimate_confidence": "low",
 "estimate_evidence": "(entity, hash): stores the hash in a free one of 3 slots (+0x948 stride 0x18) of component 0x21, or queues the write. Scripts pass Hash(\"human_left_hand\") right after TASK_CARRIABLE; 0xB5E6 clears all three slots."
}
```
