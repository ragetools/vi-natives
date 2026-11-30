---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_GET_GUID_CONTENT_INDEX

```c
// 0x2F6D5909FD4B7B21
BOOL _TRY_GET_GUID_CONTENT_INDEX(Entity p0, Any p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04A967D0",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_TRY_GET_GUID_CONTENT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks the guid up in the instance map DAT_14a922d08 then the content map DAT_14a922c10, checks the entry type and writes an int16 index; scripts pass the result to 0x264B."
}
```
