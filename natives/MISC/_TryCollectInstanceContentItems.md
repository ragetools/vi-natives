---
ns: MISC
confidence: rage.tools estimate low
---
## _TRY_COLLECT_INSTANCE_CONTENT_ITEMS

```c
// 0x264BF4E193553E32
BOOL _TRY_COLLECT_INSTANCE_CONTENT_ITEMS(Entity p0, int p1, BOOL p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x04A96700",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 1,
 "estimate": "MISC::_TRY_COLLECT_INSTANCE_CONTENT_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "141a5fdf0 finds the guid's content entry in DAT_14a922c08/c10 and calls 14188ee20 with the int16 index (from 0x2F6D) filling an out array; story scripts use it when a flag bit is set."
}
```
