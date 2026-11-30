---
ns: ENTITY
aliases: ["_CLEAR_ENTITY_INTERACTION_PROMPT"]
confidence: rage.tools exe-ghidra-consensus
---
## _CLEAR_ENTITY_INTERACTION_SLOT_PROMPT

```c
// 0xD92FEE40335611E3
void _CLEAR_ENTITY_INTERACTION_SLOT_PROMPT(Entity p0, int slot);
```

## Parameters
* **p0**:
* **slot**:

## Research
```json
{
 "rva": "0x03C06280",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(entity, slot<4): zeroes +0x38+slot*4 of the +0x1e0 extension; else branch of 0xB814DD7D7D67D47D(entity, slot, hash); slot 2 cleared before TASK_CARRIABLE on a carriable. | blind second reading: _CLEAR_ENTITY_INTERACTION_SLOT_PROMPT"
}
```
