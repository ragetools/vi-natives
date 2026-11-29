---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _IS_SCRIPT_INSTANCE_UNAVAILABLE

```c
// 0xBF689561B112C108
unsigned int _IS_SCRIPT_INSTANCE_UNAVAILABLE(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89660",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SCRIPT::_IS_SCRIPT_INSTANCE_UNAVAILABLE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (instance handle) -> status: pool DAT_14a922ec8 (index<<8 | generation, the pool of 0x7C90/0xB485/0x6DE2), 5 when stale else 141890420(record); scripts take an instance only when it returns 0; IS_ prefix forced, returns u32 not bool"
}
```
