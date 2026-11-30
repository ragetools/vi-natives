---
ns: MISC
aliases: ["_TRY_GET_RECORD_FOR_LOCATION"]
confidence: rage.tools estimate low
---
## _TRY_GET_RECORD_VALUE

```c
// 0x50C39669FE3B360B
BOOL _TRY_GET_RECORD_VALUE(int p0, int p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A96900",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_RECORD_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "142b2f610 hashes (id<<16 | byte + 0x200) into a locked map and writes the entry's first int; returns whether found. Sorts after _TRY_GET_OBJECT_GUID."
}
```
