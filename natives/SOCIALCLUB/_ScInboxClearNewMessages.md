---
ns: SOCIALCLUB
confidence: rage.tools estimate low
---
## _SC_INBOX_CLEAR_NEW_MESSAGES

```c
// 0xA22ED4904073E43C
void _SC_INBOX_CLEAR_NEW_MESSAGES(unsigned int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04C165C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SOCIALCLUB::_SC_INBOX_CLEAR_NEW_MESSAGES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (feed hash, bool) -> 14323e4c0: clears the feed's new flag +0x58 and marks every message with the bool (14323e6a0), then 14323e660; called with (0xF10E895C, 1) on cleanup"
}
```
