---
ns: GRAPHICS
confidence: rage.tools exe-behaviour-medium
---
## _GET_LAST_COMPLETED_SORTED_LIST_OF_PHOTOS

```c
// 0xC6DE7361B22171E9
void _GET_LAST_COMPLETED_SORTED_LIST_OF_PHOTOS(Any* p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C0B520",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(&array) void: 1428c0bc0 sizes a script array by 1428bde10(flags) and fills it with 1428be420 for gallery flags 1428bf990(1) (current character); the one caller runs it after QUEUE_OPERATION_TO_CREATE_SORTED_LIST_OF_PHOTOS once GET_STATUS_OF_SORTED_LIST_OPERATION == 0; wording forced by the bracket (before 0x7F9A _GET_LAST_DRAWN_POSITION_OF_ENTITY_BONE)"
}
```
