---
ns: UNKNOWN
confidence: rage.tools estimate low
---
## _CLEAR_FORCED_EVENT

```c
// 0xD9EAEE483BF333D0
void _CLEAR_FORCED_EVENT(unsigned int p0);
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
 "estimate": "UNKNOWN::_CLEAR_FORCED_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash): 142dd61d0 removes the entry keyed by the hash from map 14ab76ad0 (the map D66C fills) and from its second map, then 145b34640; called with CLEAR_PLAYER_WANTED_LEVEL; bracket CLEAR_FOCUS..CLEAR_HD_AREA; noun invented"
}
```
