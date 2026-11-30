---
ns: STREAMING
aliases: ["SET_GROUP_STREAMING_PRIORITY"]
confidence: rage.tools estimate low
---
## _SET_AREA_VALUE

```c
// 0x2F4A88ADBC88B9E7
void _SET_AREA_VALUE(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04462170",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "STREAMING::_SET_AREA_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "Finds the current record (helper shared with SET_HD_AREA), binary-searches table 147bd5a40 for it and copies the 16-byte value into the slot keyed by id (main slot +0x28 or a 0x14-stride sub-list); gamemodes passes (id, ref value); nouns guessed"
}
```
