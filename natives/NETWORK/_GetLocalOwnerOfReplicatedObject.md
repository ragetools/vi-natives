---
ns: NETWORK
confidence: rage.tools estimate low
---
## _GET_LOCAL_OWNER_OF_REPLICATED_OBJECT

```c
// 0xF4E94F908573B33D
int _GET_LOCAL_OWNER_OF_REPLICATED_OBJECT(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13550",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "NETWORK::_GET_LOCAL_OWNER_OF_REPLICATED_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: stub: writes 0 to the return cell, the argument is unused; called on the same script objects as the wave-3 stubs (0x217B _IS_REPLICATED_OBJECT_REGISTERED), its int passed to a setter or tested != 0; between 0x2721 and _GET_MOBILE_PHONE_STATE_FOR_PED; a stub cannot show its meaning"
}
```
