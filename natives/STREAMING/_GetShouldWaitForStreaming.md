---
ns: STREAMING
confidence: rage.tools estimate low
---
## _GET_SHOULD_WAIT_FOR_STREAMING

```c
// 0x2AF962D0FF6A627F
BOOL _GET_SHOULD_WAIT_FOR_STREAMING();
```

## Return value

## Research
```json
{
 "rva": "0x0445F400",
 "calls": 1,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "STREAMING::_GET_SHOULD_WAIT_FOR_STREAMING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> bool: object DAT_14aad4500 active (+0x20 == 1) and 140638570(obj, 0x457) > 0; one call ORs it into a wait condition; meaning guessed"
}
```
