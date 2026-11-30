---
ns: SOCIALCLUB
aliases: ["_SC_INBOX_GET_HAS_NEW_MESSAGES"]
confidence: rage.tools estimate low
---
## _SC_INBOX_ARE_MESSAGES_MARKED

```c
// 0x0C0E746EFC703F7D
Hash _SC_INBOX_ARE_MESSAGES_MARKED(int p0);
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
 "estimate": "SOCIALCLUB::_SC_INBOX_ARE_MESSAGES_MARKED",
 "estimate_confidence": "low",
 "estimate_evidence": "Returns byte +0x58 of the feed record (0 when not found), the flag 0xA22E clears and 0xC324 sets; the script leaves its waiting state when it is not 1 and then reads _SC_INBOX_GET_TOTAL_NUM_MESSAGES."
}
```
