---
ns: OBJECT
confidence: rage.tools estimate low
---
## _REGISTER_ON_DOOR_EVENT

```c
// 0x8D486C72956C89A0
void _REGISTER_ON_DOOR_EVENT(Any p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD59B0",
 "calls": 49,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_REGISTER_ON_DOOR_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "(door, delegate): same door callback machinery, counter +0x27, list 0x147c229c8; callbacks switch on an event int 0..9; scripts pass _GET_DOOR_FROM_HASH doors."
}
```
