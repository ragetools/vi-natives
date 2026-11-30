---
ns: SOCIALCLUB
confidence: rage.tools exe-ghidra-consensus
---
## _SC_INBOX_MARK_MESSAGES

```c
// 0xC324BB1B5ACEEFBB
void _SC_INBOX_MARK_MESSAGES(Hash feed, int count, Any messageGuids);
```

## Parameters
* **feed**:
* **count**:
* **messageGuids**:

## Research
```json
{
 "rva": "0x04C16730",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "For each Guid in the array calls 14323eae0(mgr, guid, index < count, 5000) (the per-message routine 0x48F4 uses), then sets the feed's byte +0x58 = 1; the script passes 1 and the Guids it showed. | blind second reading: _SC_INBOX_PUSH_MESSAGES"
}
```
