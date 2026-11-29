---
ns: SOCIALCLUB
confidence: rage.tools estimate low
---
## _SC_INBOX_GET_HAS_NEW_MESSAGES

```c
// 0x0C0E746EFC703F7D
unsigned int _SC_INBOX_GET_HAS_NEW_MESSAGES(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C16610",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SOCIALCLUB::_SC_INBOX_GET_HAS_NEW_MESSAGES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (feed hash) -> byte +0x58 of the feed record (1432400b0 on manager 0x148018548), the flag 0xA22E clears; the script leaves its state when it is not 1"
}
```
