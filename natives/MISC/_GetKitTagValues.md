---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_KIT_TAG_VALUES

```c
// 0xE5F387B05E55867B
BOOL _GET_KIT_TAG_VALUES(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E86390",
 "calls": 86,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "MISC::_GET_KIT_TAG_VALUES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (kit, tag e.g. 0xA9473AB4, &out) -> bool: 143e46150 reads the kit's sorted attribute table (+0x30/+0x38) into a 0x40-entry buffer, copied to the script array; near UNLOCK_IS_UNLOCKED"
}
```
