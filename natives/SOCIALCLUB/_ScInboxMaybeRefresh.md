---
ns: SOCIALCLUB
confidence: rage.tools exe-ghidra-medium
---
## _SC_INBOX_MAYBE_REFRESH

```c
// 0x2C0B666F97C78603
void _SC_INBOX_MAYBE_REFRESH(Hash feed);
```

## Parameters
* **feed**:

## Research
```json
{
 "rva": "0x04C16780",
 "calls": 7,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "Unless feed +0x5a == 1, when the time since +0x38 exceeds a tunable interval (0x16d3630e, 1800) and state +0x59 == 2, re-requests the feed (14323e7d0); scripts call it before reading the inbox and when access is granted.",
 "estimate": "SOCIALCLUB::_SC_INBOX_MAYBE_REFRESH",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (feed hash) -> 14323e750: unless +0x5a == 1, when the time since +0x38 exceeds the interval (14323e7b0) and state +0x59 == 2, re-requests the feed (14323e7d0); scripts call it before reading feed 0xF10E895C"
}
```
