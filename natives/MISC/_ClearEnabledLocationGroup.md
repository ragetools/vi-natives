---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_ENABLED_LOCATION_GROUP

```c
// 0x43F6C662AC4B7271
void _CLEAR_ENABLED_LOCATION_GROUP(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CCE170",
 "calls": 36,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_ENABLED_LOCATION_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "143cea8f0 -> 142f69b20 finds the hash in the group map 0x149e250b0 of the content-location manager and refreshes every location in it (140314900); scripts call it once when their enabled flag is set, then clear the flag."
}
```
