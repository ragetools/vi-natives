---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _ARE_ALL_PLANE_AILERONS_INTACT

```c
// 0xF775565A7369F548
BOOL _ARE_ALL_PLANE_AILERONS_INTACT(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A7E9B0",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "VEHICLE::_ARE_ALL_PLANE_AILERONS_INTACT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (vehicle) -> bool: plane only (+0xfa == 1); 143827eb0 walks part array +0x10/+0x18 of plane component 140a57c20 and is true when it is non-empty and every part is intact (140a57b70/140a57bc0); scripts call it in a vehicle-health sweep with ARE_PLANE_CONTROL_PANELS_INTACT and its siblings; which surface +0x10 holds is guessed (control panels 1418ae870 aggregate +0x10, +0x20, ...)"
}
```
