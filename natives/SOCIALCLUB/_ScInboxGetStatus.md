---
ns: SOCIALCLUB
confidence: rage.tools exe-ghidra-medium
---
## _SC_INBOX_GET_STATUS

```c
// 0xF136C94E1547734E
int _SC_INBOX_GET_STATUS(Hash feed);
```

## Parameters
* **feed**:

## Return value

## Research
```json
{
 "rva": "0x04C16670",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Returns byte +0x28 of the feed record (0 when not found); scripts compare it with 1 (pending) and 2 (ready) around _SC_INBOX_GET_TOTAL_NUM_MESSAGES.",
 "estimate": "SOCIALCLUB::_SC_INBOX_GET_STATUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (feed hash) -> byte +0x28 of the feed record; scripts compare it with 1 and 2 before reading the count"
}
```
