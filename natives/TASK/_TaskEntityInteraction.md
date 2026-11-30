---
ns: TASK
aliases: ["_TASK_EQUIP_ITEM"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _TASK_ENTITY_INTERACTION

```c
// 0xCEEFB77101293046
BOOL _TASK_ENTITY_INTERACTION(Ped p0, Any* params);
```

## Parameters
* **p0**:
* **params**:

## Return value

## Research
```json
{
 "rva": "0x044C4D60",
 "calls": 203,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Builds a task from a params struct (flags, type f_4, target entity or coords) through builders shared with seven natives and _REGISTER_ENTITY_INTERACTION's helper; targets include a door object and peds; 203 calls. Interaction kind unknown. | third blind reading agrees: _TASK_ENTITY_INTERACTION"
}
```
