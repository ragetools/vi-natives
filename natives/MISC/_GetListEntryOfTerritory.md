---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_LIST_ENTRY_OF_TERRITORY

```c
// 0x6A19993CF58EAD74
BOOL _GET_LIST_ENTRY_OF_TERRITORY(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03C0B800",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_LIST_ENTRY_OF_TERRITORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, key, &out 28 bytes) -> bool: 142afc2c0 scans the 28-byte list of record 142af8520(hash) for the key and copies the entry out; callers return when not found, then seed System.Random; same 28-byte shape as 0x4294"
}
```
