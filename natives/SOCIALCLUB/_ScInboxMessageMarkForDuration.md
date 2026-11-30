---
ns: SOCIALCLUB
aliases: ["_RESET_GUID_ENTITY_TIMER"]
confidence: rage.tools estimate low
---
## _SC_INBOX_MESSAGE_MARK_FOR_DURATION

```c
// 0x48F4E68CB83A49BF
void _SC_INBOX_MESSAGE_MARK_FOR_DURATION(Entity p0, BOOL p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04C16890",
 "calls": 12,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "SOCIALCLUB::_SC_INBOX_MESSAGE_MARK_FOR_DURATION",
 "estimate_confidence": "low",
 "estimate_evidence": "Converts the Guid and calls 14323eae0(mgr, guid, bool, ms) -> 14323e980(mgr, msg, 1, bool, ms), the per-message marking 0xC324 does in bulk; scripts pass (guid, 0, 5000) in loops and (guid, 1, 10000) after handling a message."
}
```
