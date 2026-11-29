---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_IDENTIFIER_OF_KIT_ATTRIBUTE

```c
// 0xEE7226110FF2DCC4
BOOL _GET_IDENTIFIER_OF_KIT_ATTRIBUTE(Any p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E85B00",
 "calls": 22,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_IDENTIFIER_OF_KIT_ATTRIBUTE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (kit, attribute 0x002F77D9, &out) -> bool: attribute lookup 143e46150 (kit +0x30/+0x38 sorted 0x18-byte entries), 143e48f50, string pool 14abc4288 -> HashString out; same 0x002F77D9 key as 0xE9714D05 on collections"
}
```
