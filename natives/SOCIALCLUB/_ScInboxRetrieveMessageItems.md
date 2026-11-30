---
ns: SOCIALCLUB
confidence: rage.tools exe-ghidra-medium
---
## _SC_INBOX_RETRIEVE_MESSAGE_ITEMS

```c
// 0x424FA48F4E6D5D82
void _SC_INBOX_RETRIEVE_MESSAGE_ITEMS(unsigned int p0, Entity p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04C169C0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Collects up to 32 feed messages whose Guid matches and fills a script array (type_39D7F6B501875184[]) from them; called with 0xF10E895C when the message's flag f_8B/f_8C is set, then the array length is checked.",
 "estimate": "SOCIALCLUB::_SC_INBOX_RETRIEVE_MESSAGE_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (feed hash, message Guid, array*) -> 144c1a6d0 fills a script array (type_39D7F6B501875184[]) for that message; called with 0xF10E895C when the message's flag f_8B/f_8C is set; last before SET_ACTIVATE_"
}
```
