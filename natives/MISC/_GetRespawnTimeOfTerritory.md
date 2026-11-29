---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_RESPAWN_TIME_OF_TERRITORY

```c
// 0x8B8AE2175CD2651A
int _GET_RESPAWN_TIME_OF_TERRITORY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0C450",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_RESPAWN_TIME_OF_TERRITORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash) -> compound record (142ace490) int +0x1c, next to the +0x18 time of 0x5CF9; the caller tests > 0; noun a guess"
}
```
