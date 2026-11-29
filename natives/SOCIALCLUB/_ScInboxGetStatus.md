---
ns: SOCIALCLUB
confidence: rage.tools estimate low
---
## _SC_INBOX_GET_STATUS

```c
// 0xF136C94E1547734E
unsigned int _SC_INBOX_GET_STATUS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C16670",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SOCIALCLUB::_SC_INBOX_GET_STATUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (feed hash) -> byte +0x28 of the feed record; scripts compare it with 1 and 2 before reading the count"
}
```
