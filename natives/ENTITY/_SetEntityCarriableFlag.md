---
ns: ENTITY
aliases: ["_SET_ENTITY_PERSISTENT_FLAG"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_ENTITY_CARRIABLE_FLAG

```c
// 0x6CAF7C79B4758F44
void _SET_ENTITY_CARRIABLE_FLAG(Entity p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x04C16AE0",
 "calls": 43,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Gets or creates the entity's extension (the one TASK_CARRIABLE/_SET_LOOT_CASH_AMOUNT use, via DAT_14ab56e30) and sets or clears bit 2 of +0x180, notifying via +0x1a0; scripts toggle it on pinned map entities next to 0x3C83/0x78CF. | blind second reading: _SET_ENTITY_CARRIABLE"
}
```
