---
ns: MISC
confidence: rage.tools estimate low
---
## _CLEAR_FORCED_EVENT

```c
// 0xD9EAEE483BF333D0
void _CLEAR_FORCED_EVENT(Hash p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x0445C860",
 "calls": 43,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_CLEAR_FORCED_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "144487e20 removes the entry keyed by the hash from map 14ab76ad0 (0x70-byte entries, filled by 0xD66CDDD3) and runs 142dd5160 on it; 43 calls with literal hashes at mission/encounter cleanup"
}
```
