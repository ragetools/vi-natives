---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TRY_COLLECT_INSTANCE_CONTENT_ITEMS

```c
// 0x264BF4E193553E32
BOOL _TRY_COLLECT_INSTANCE_CONTENT_ITEMS(Entity p0, int p1, BOOL p2, Any p3);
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
 "estimate": "SCRIPT::_TRY_COLLECT_INSTANCE_CONTENT_ITEMS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (System.Guid, int16, bool, &int[]) -> bool: 141a5fdf0 finds the content entry in DAT_14a922c08/c10 and calls 14188ee20 on DAT_14a922f78 with the int16 0x2F6D returns, filling an int array the script iterates; operation guessed"
}
```
