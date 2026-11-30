---
ns: MISC
aliases: ["_SET_DATA_HASH_FOR_THIS_SCRIPT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_CURRENT_GOAL_CONTEXT

```c
// 0x3018DD44F15019DC
void _SET_CURRENT_GOAL_CONTEXT(Hash goal_context);
```

## Parameters
* **goal_context**:

## Research
```json
{
 "rva": "0x03C12C20",
 "calls": 8,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Callee runs SharedBy4_ActivateGoalContext and stores the hash into the active goal table slot. Called with literal goal context hashes in story init functions next to MISC._ADD_CHILD_GOAL_CONTEXT. | third blind reading agrees: _SET_CURRENT_GOAL_CONTEXT"
}
```
