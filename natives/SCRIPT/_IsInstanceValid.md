---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _IS_INSTANCE_VALID

```c
// 0x7C9005E835A5EA6D
BOOL _IS_INSTANCE_VALID(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A88F70",
 "calls": 54,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SCRIPT::_IS_INSTANCE_VALID",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: int handle -> pool DAT_14a922ec8 (index >> 8, generation byte) live check; that pool is used by the same functions as the GUID map of 0xFDE5/0x80FE; handles come from 0x21B255C247FD2A6A"
}
```
