---
ns: MISC
aliases: ["_RELEASE_HASH_REQUEST"]
confidence: rage.tools estimate low
---
## _RELEASE_AREA_DATA

```c
// 0x3CFD57A79D6877CE
void _RELEASE_AREA_DATA(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E8EE00",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_RELEASE_AREA_DATA",
 "estimate_confidence": "low",
 "estimate_evidence": "removes the hash from the current script thread's entry in the map of singleton 0x14856e340 (shared with SET_SNOW); scripts call it only when 0x53E6(hash) is true; release half of 0x5F1F request"
}
```
