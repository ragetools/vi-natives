---
ns: PED
confidence: rage.tools estimate low
---
## _ADD_ITEM_TO_AI_GROUP_SECTION

```c
// 0xEC9C32E731043EA8
void _ADD_ITEM_TO_AI_GROUP_SECTION(Entity p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF0A70",
 "calls": 939,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "PED::_ADD_ITEM_TO_AI_GROUP_SECTION",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_14599a920 resolves the group handle (same resolver as _REMOVE_MEMBER_FROM_AI_GROUP), requires section<4, builds an item from the script object's type hash (FUN_141a7be30 switch) and appends it (FUN_14599a9b0); 939 calls on handles from 0x9E922CE01563A2C8"
}
```
