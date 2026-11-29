---
ns: PERSCHAR
confidence: rage.tools exe-behaviour-medium
---
## _GET_SCHEDULE_CURRENT_ENTRY_OF_PERSCHAR

```c
// 0x36D5CFBB96879B6A
int _GET_SCHEDULE_CURRENT_ENTRY_OF_PERSCHAR(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BCE6D0",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "perschar handle -> schedule object (+0x28) +0x10 int; scripts pass the result straight to 0x55F1 (perschar, index) for a position; GET_S.. bracket after GET_SAFE_COORD_FOR_PED"
}
```
