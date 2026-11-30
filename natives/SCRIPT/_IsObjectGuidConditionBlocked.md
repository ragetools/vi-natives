---
ns: SCRIPT
aliases: ["_IS_PAUSE_CONDITION_MET_FOR_SCRIPT"]
confidence: rage.tools estimate low
---
## _IS_OBJECT_GUID_CONDITION_BLOCKED

```c
// 0xEADD6B39D749F8B8
BOOL _IS_OBJECT_GUID_CONDITION_BLOCKED(Entity p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x04A89190",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "SCRIPT::_IS_OBJECT_GUID_CONDITION_BLOCKED",
 "estimate_confidence": "low",
 "estimate_evidence": "Clears *out, looks the 16-byte GUID up in the GUID map DAT_14a922c08, evaluates record +0x18 for the given type (14040f6d0) with an out reason; worldevents passes this thread's GUID, 1, &reason and returns 400 when true. Twin of 0xE540."
}
```
