---
ns: VEHICLE
confidence: rage.tools estimate low
---
## _GET_MOD_ITEMS_ON_VEHICLE

```c
// 0xA94B764BC661FD57
void _GET_MOD_ITEMS_ON_VEHICLE(Entity p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A844F0",
 "calls": 16,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "VEHICLE::_GET_MOD_ITEMS_ON_VEHICLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: CVehicle, component 0x1E (144e68150) + 145301d10, fills a script array of every item; slot-less sibling of 0xE51D (IN_SLOT < ON keeps handler order); showroom/mechanic callers"
}
```
