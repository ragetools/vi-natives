---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_SCRIPT_AREA_EVENT_TRIGGER

```c
// 0x09E3FC0CC35714E5
void _CLEAR_SCRIPT_AREA_EVENT_TRIGGER(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C18AC0",
 "calls": 1333,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "area id + hash -> 143c20d70: removes that hash from the area's type-0x9c hash set, deleting the extension when empty; scripts call it inside event handlers with the event's (area, hash) pair, or with GET_SCRIPT_AREA_BY_NAME(h) and the same h, so the area stops raising it"
}
```
