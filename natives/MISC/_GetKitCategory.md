---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_KIT_CATEGORY

```c
// 0xDD880D8F2B9452E2
int _GET_KIT_CATEGORY(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03E862D0",
 "calls": 79,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "MISC::_GET_KIT_CATEGORY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: hash -> kit record (140065fb0, db 0) field +0x18, 0 when absent; field meaning unknown; GET_KIT fits GET_KEY_FOR_ENTITY_IN_ROOM..GET_LENGTH_OF_LITERAL_STRING"
}
```
