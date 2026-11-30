---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _IS_SCRIPT_INSTANCE_UNAVAILABLE

```c
// 0xBF689561B112C108
Hash _IS_SCRIPT_INSTANCE_UNAVAILABLE(int p0);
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
 "estimate_evidence": "Pool DAT_14a922ec8 handle (index<<8|generation): returns 5 when stale, else status from 141890420(record) which walks the GUID map; story script skips an entry (return 0) when non-zero."
}
```
