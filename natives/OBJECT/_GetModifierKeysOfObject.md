---
ns: OBJECT
confidence: rage.tools estimate low
---
## _GET_MODIFIER_KEYS_OF_OBJECT

```c
// 0xA090BB4E508ADB54
BOOL _GET_MODIFIER_KEYS_OF_OBJECT(Object p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A848B0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "OBJECT::_GET_MODIFIER_KEYS_OF_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "CObject -> component (144eaa5c0) +0x1f08 data, copies the +0x20 hash of each list entry into the script array; scripts foreach the result; noun guessed"
}
```
