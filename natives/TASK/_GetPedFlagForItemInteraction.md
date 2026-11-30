---
ns: TASK
aliases: ["GET_OWNED_RADIO_STATION_INFO"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_PED_FLAG_FOR_ITEM_INTERACTION

```c
// 0xD081442414BA38CE
BOOL _GET_PED_FLAG_FOR_ITEM_INTERACTION(int item_interaction, int flag);
```

## Parameters
* **item_interaction**:
* **flag**:

## Return value

## Research
```json
{
 "rva": "0x04BF4680",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Looks up item interaction data in hash registries by id; wrappers pass the id used by START_TASK_ITEM_INTERACTION. Exact flag semantics unknown. | third blind reading agrees: _GET_PED_IN_ITEM_INTERACTION"
}
```
