---
ns: OBJECT
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_DOOR_ENTITY_GROUP

```c
// 0xC4502554656C40E2
int _GET_DOOR_ENTITY_GROUP(Any door);
```

## Parameters
* **door**:

## Return value

## Research
```json
{
 "rva": "0x03CD19D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "143ce2ab0: door record from 1417ca600 (shared with _CLOSE_DOOR etc.); its byte +0x105 picks the n-th occupied slot of table 0x147c22950/58 and returns that slot's key, 0 when none. Sorts between _GET_DOOR_ENTITY_FLAG and _GET_DOOR_FROM_ENTITY. | third blind reading agrees: _GET_DOOR_ENTITY_GROUP_HASH"
}
```
