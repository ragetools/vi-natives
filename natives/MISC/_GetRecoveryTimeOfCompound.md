---
ns: MISC
aliases: ["_GET_RECOVERY_TIME_OF_TERRITORY"]
confidence: rage.tools estimate low
---
## _GET_RECOVERY_TIME_OF_COMPOUND

```c
// 0x5CF9E36084F43F80
int _GET_RECOVERY_TIME_OF_COMPOUND(int p0);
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
 "estimate": "MISC::_GET_RECOVERY_TIME_OF_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "Compound record (142ace490) int +0x18, a base-year seconds time: scripts return 3 when <= 0, compare it with CLOCK._GET_SECONDS_SINCE_BASE_YEAR, skipped when _IS_STATE_FLAG_OF_COMPOUND_SET(10). Noun guessed."
}
```
