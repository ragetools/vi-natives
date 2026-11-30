---
ns: MISC
aliases: ["_SET_CONTENT_LOCATION_ENABLED"]
confidence: rage.tools estimate low
---
## _SET_DISCOVERY_LOCATION_ENABLED

```c
// 0x480014E54CD33903
void _SET_DISCOVERY_LOCATION_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03CD6C10",
 "calls": 250,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_DISCOVERY_LOCATION_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_140410be0(id, bool, 2,1,1) toggles flag 0 of the content-location entry and links it in manager 0x149e24fe0; scripts enable it in Method_4 setup; noun is a placeholder forced by order after 0x8662."
}
```
