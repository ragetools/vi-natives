---
ns: SOCIALCLUB
confidence: rage.tools estimate low
---
## _SC_INBOX_MARK_MESSAGES

```c
// 0xC324BB1B5ACEEFBB
void _SC_INBOX_MARK_MESSAGES(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04C16730",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "SOCIALCLUB::_SC_INBOX_MARK_MESSAGES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (feed hash, int status, System.Guid[]) -> 14323ea80(feed, array+0x28, status) when the array is non-empty; the script passes status 1 and the Guids it showed"
}
```
