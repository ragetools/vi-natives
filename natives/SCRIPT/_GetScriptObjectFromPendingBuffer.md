---
ns: SCRIPT
aliases: ["GET_STATUS_OF_LOAD_MISSION_CREATOR_PHOTO"]
confidence: rage.tools estimate low
---
## _GET_SCRIPT_OBJECT_FROM_PENDING_BUFFER

```c
// 0x57CF6D095691C719
BOOL _GET_SCRIPT_OBJECT_FROM_PENDING_BUFFER(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0C5E0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "SCRIPT::_GET_SCRIPT_OBJECT_FROM_PENDING_BUFFER",
 "estimate_confidence": "low",
 "estimate_evidence": "Takes a pending global buffer, creates a script object (code shared with _SERIALIZE_SCRIPT_OBJECT), copies the buffer into it, writes its handle out, frees and clears the buffer; returns whether one was pending. Caller casts the object to a script type."
}
```
