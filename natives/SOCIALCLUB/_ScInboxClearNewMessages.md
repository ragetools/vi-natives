---
ns: SOCIALCLUB
confidence: rage.tools exe-ghidra-consensus
---
## _SC_INBOX_CLEAR_NEW_MESSAGES

```c
// 0xA22ED4904073E43C
void _SC_INBOX_CLEAR_NEW_MESSAGES(Hash feed, BOOL p1);
```

## Parameters
* **feed**:
* **p1**:

## Research
```json
{
 "rva": "0x04C165C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "Finds the feed record, clears its byte +0x58 (the flag 0x0C0E reads, 0xC324 sets) and resets every message with the bool (14323e6a0), then 14323e660; called (0xF10E895C, 1) on UI cleanup. | blind second reading: _SC_INBOX_CLEAR_MESSAGES"
}
```
