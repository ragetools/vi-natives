---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _QUERY_ENTITY_ATTACHED_AT_SLOT

```c
// 0xD53C9847DDA58665
BOOL _QUERY_ENTITY_ATTACHED_AT_SLOT(Entity p0, unsigned int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0FEE0",
 "calls": 149,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(entity, slot, out*) -> bool: slot view FUN_144f3ef00 shared with shipped _GET_ENTITY_ATTACHED_AT_SLOT and ECDA/562E, lookup FUN_1405487b0, writes item hash at out+0, attached entity handle at out+4, object extra at out+0x14, record +0x34 at out+0x24; slots resolve to human_right_hand, human_left_hand, human_duffle_back; bracket PROCESS_ENTITY_ATTACHMENTS..QUEUE_OPERATION_TO_CREATE_SORTED_LIST_OF_"
}
```
