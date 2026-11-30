---
ns: MISC
confidence: rage.tools estimate low
---
## _ZERO_ACTIVITY_GUIDS

```c
// 0x28DE783E70651B27
void _ZERO_ACTIVITY_GUIDS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03CDA0D0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_ZERO_ACTIVITY_GUIDS",
 "estimate_confidence": "low",
 "estimate_evidence": "0x143cdaf60 finds the record for key in map 0x1492dff90, marks it dirty and empties its hash set; gamemodes calls it right before 0x16BD(key, guid) when the 16-byte guid is non-zero, then reads it back with 0x8F26"
}
```
