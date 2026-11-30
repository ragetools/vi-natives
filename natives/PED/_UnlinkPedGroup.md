---
ns: PED
aliases: ["SET_DEBUG_CAM_MODE"]
confidence: rage.tools estimate low
---
## _UNLINK_PED_GROUP

```c
// 0x9B1C7A04C6E4296C
void _UNLINK_PED_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CD9AF0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PED::_UNLINK_PED_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "0x143cdb6d0: if id is in list 0x1492e1dc0, walks pool 0x1499ab290 and clears the id from each entity (0x140d36190/360e0 by flags +8/+9), then removes id; same family as 0xC846; called in a Method_5 disable path"
}
```
