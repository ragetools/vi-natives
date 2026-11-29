---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_NUMBER_OF_ENTRY_POINTS_OF_TERRITORY

```c
// 0x3A0AF4C29C855645
int _GET_NUMBER_OF_ENTRY_POINTS_OF_TERRITORY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0BB60",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_NUMBER_OF_ENTRY_POINTS_OF_TERRITORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash) -> compound record (142ace490) int +0x6c, the count of the 16-byte position array +0x70 that 0x6D8E indexes; the caller loops 0..count-1 calling 0x6D8E; ENTRY is a guess"
}
```
