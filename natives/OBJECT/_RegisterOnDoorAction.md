---
ns: OBJECT
confidence: rage.tools estimate low
---
## _REGISTER_ON_DOOR_ACTION

```c
// 0xF0959BCF3DE80019
void _REGISTER_ON_DOOR_ACTION(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD5960",
 "calls": 60,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_REGISTER_ON_DOOR_ACTION",
 "estimate_confidence": "low",
 "estimate_evidence": "(door, delegate): finds door (SharedBy38_CloseDoor), bumps counter +0x28 and appends {door, delegate} to list 0x147c229d8; scripts pass _GET_DOOR_FROM_HASH results and a member function."
}
```
