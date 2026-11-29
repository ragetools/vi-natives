---
ns: UIEVENTS
confidence: rage.tools exe-behaviour-medium
---
## _EVENTS_UI_NOTIFY_FIELD_CHANGED_BY_HASH

```c
// 0x329EE9EE5730DA8C
void _EVENTS_UI_NOTIFY_FIELD_CHANGED_BY_HASH(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CC950",
 "calls": 1175,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash, field*) -> FUN_1456b6b10(UI manager, &hash, field, 2) queues a change notice; every call stores the field after an Equals check, then passes one fixed source hash (0x87BA8D29 for f_28, f_29 and f_2C); sorts before 0x635B"
}
```
