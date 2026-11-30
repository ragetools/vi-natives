---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_GENERATED_ENTITIES_IN_SCRIPT_AREA

```c
// 0x3CF6F9E680CEF858
void _CLEAR_GENERATED_ENTITIES_IN_SCRIPT_AREA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC7AA0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_GENERATED_ENTITIES_IN_SCRIPT_AREA",
 "estimate_confidence": "low",
 "estimate_evidence": "(area hash): looks the script area up in the hash map at 14ab5d238, then walks the population entity pool with a position predicate; billionairepenthouse calls it with the same hash before MISC._CLEAR_VOLUME_AREA"
}
```
