---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _ADD_INTERACTION_ENTITY_CONTEXT

```c
// 0x0B4FE790A3F92FF0
BOOL _ADD_INTERACTION_ENTITY_CONTEXT(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x044FBE20",
 "calls": 10,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, hash)->bool: generic entity resolver FUN_140350170; FUN_14286cf60 validates the hash in the interaction-context table DAT_148efdb40 (FUN_1401b1e00, the table 0x916477ADD9DAFE41 uses) and adds it to the entity's component (FUN_145324240, FUN_143531a80, refresh FUN_143531dd0); scripts pass the same context hashes 0x48E487D2/0x43491B04 to 0x9164 and to this; sorts after 0x9164 only with its "
}
```
