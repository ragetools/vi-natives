---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _CLEAR_ALL_SCRIPT_AREA_EVENT_TRIGGERS

```c
// 0x36D9BB332F527F59
void _CLEAR_ALL_SCRIPT_AREA_EVENT_TRIGGERS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C18A20",
 "calls": 113,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "area id -> 143c210d0: gets extension type 0x9c (a hash set, 0x50-byte swiss groups), marks every slot deleted (0x80), count=0, deletes the extension when it is empty and refreshes; 09E3 removes one hash from the same set"
}
```
