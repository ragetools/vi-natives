---
ns: ENTITY
confidence: rage.tools exe-ghidra-consensus
---
## _SET_ENTITY_INTERACTION_PROMPT

```c
// 0xB814DD7D7D67D47D
void _SET_ENTITY_INTERACTION_PROMPT(Entity p0, int slot, Hash prompt);
```

## Parameters
* **p0**:
* **slot**:
* **prompt**:

## Research
```json
{
 "rva": "0x03C140D0",
 "calls": 16,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Dynamic entity, slot<4: stores a hash at +0x38+slot*4 of component 0x22 (0 clears); scripts pass slot 2 and literal hashes on carriables next to _SET_ENTITY_CARRYING_FLAG and TASK_CARRIABLE. | blind second reading: _SET_ENTITY_INTERACTION_PROMPT_TEXT"
}
```
