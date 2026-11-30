---
ns: LAW
aliases: ["_SET_WANTED_ACTION_DISPATCH_ALLOWED"]
confidence: rage.tools estimate low
---
## _SET_USE_DISPATCH_RESPONSE

```c
// 0x83959D5574D7F0BE
void _SET_USE_DISPATCH_RESPONSE(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E917C0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_SET_USE_DISPATCH_RESPONSE",
 "estimate_confidence": "low",
 "estimate_evidence": "Resolves the wanted incident (141397390), and on a type-1 incident sets bit 35 of the flags +0xb240; scripts pass _GET_WANTED_INCIDENT_FOR_PED and call it beside SET_DISPATCH_COPS_FOR_PLAYER(id,1). Exact flag meaning unknown."
}
```
