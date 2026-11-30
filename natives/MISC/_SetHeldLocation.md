---
ns: MISC
aliases: ["_SET_LOCATION_REGISTERED_FOR_SCRIPT"]
confidence: rage.tools estimate low
---
## _SET_HELD_LOCATION

```c
// 0x6DA2FD9E44C7B556
void _SET_HELD_LOCATION(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD75A0",
 "calls": 138,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_HELD_LOCATION",
 "estimate_confidence": "low",
 "estimate_evidence": "adds or removes a (script id, hash) hold in list 0x1492dfaf0 and notifies the location system (0x142f69230, list 0x149e253a0); scripts hold Hash(\"realestate\") etc. while active and release with 0. Noun placeholder kept before _SET_HOURS_IN_SECONDS."
}
```
