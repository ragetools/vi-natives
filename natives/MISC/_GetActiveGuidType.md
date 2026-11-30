---
ns: MISC
aliases: ["_GET_ACTIVE_FLAG_OF_ITEM_GUID"]
confidence: rage.tools estimate low
---
## _GET_ACTIVE_GUID_TYPE

```c
// 0x5EDFE108B19BE3E9
BOOL _GET_ACTIVE_GUID_TYPE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A81A90",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_ACTIVE_GUID_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "Turns the 2-cell guid into a key (145258940, shared with _IS_VALID_GUID), looks it up in the content map DAT_14a922c10 and returns a byte of the entry; scripts pass _GET_SCRIPT_THREAD_GUID and compare the result with 2, 4 or 6."
}
```
