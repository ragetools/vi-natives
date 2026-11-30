---
ns: SCRIPT
aliases: ["_TAG_GET_AI_COMBAT_GOAL_DATA"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _TAG_GET_AI_COMBAT_GROUP_DATA

```c
// 0x046647A0E676706E
BOOL _TAG_GET_AI_COMBAT_GROUP_DATA(Hash tag, int scope, Any* outData);
```

## Parameters
* **tag**:
* **scope**:
* **outData**:

## Return value

## Research
```json
{
 "rva": "0x04466430",
 "calls": 31,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag,scope,&out): finds the tag's record and copies it with the helper PED::_GET_COMBAT_GROUP_DEFINITION uses; returns found. A script passes the result to 0xAAAF (combat group creation); another picks the nearest with f_18==4. | adjudicated (new)"
}
```
