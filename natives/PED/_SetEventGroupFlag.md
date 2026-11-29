---
ns: PED
confidence: rage.tools estimate low
---
## _SET_EVENT_GROUP_FLAG

```c
// 0xB9779FC2E144E599
void _SET_EVENT_GROUP_FLAG(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD6D70",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PED::_SET_EVENT_GROUP_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, bool) -> 144be3090: hash map DAT_14a9e9058 (+0x78 buckets, +0x80 count, 0x199E0-byte records) entry 1424d0e50 sets bit 1 of +0x199BF; scripts pass a scope id built by headerdata and clear it before REMOVE_RELATIONSHIP_GROUP; record kind unknown"
}
```
