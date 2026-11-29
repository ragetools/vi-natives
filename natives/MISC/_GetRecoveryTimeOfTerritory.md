---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_RECOVERY_TIME_OF_TERRITORY

```c
// 0x5CF9E36084F43F80
int _GET_RECOVERY_TIME_OF_TERRITORY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0C1B0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_RECOVERY_TIME_OF_TERRITORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash) -> compound record (142ace490) int +0x18, a base-year seconds time: scripts return 2 when _GET_SECONDS_SINCE_BASE_YEAR >= it, else 1, unless state flag 10 is set; read after 0x7DFC(hash, 9, now); must sort before 0x0966 (RENDERTARGET)"
}
```
