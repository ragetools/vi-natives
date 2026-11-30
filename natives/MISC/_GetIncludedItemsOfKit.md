---
ns: MISC
aliases: ["_GET_HELD_ITEMS_FOR_GUID"]
confidence: rage.tools estimate low
---
## _GET_INCLUDED_ITEMS_OF_KIT

```c
// 0xD2FA4DD15D9B71AD
BOOL _GET_INCLUDED_ITEMS_OF_KIT(Any p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03E85B60",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_INCLUDED_ITEMS_OF_KIT",
 "estimate_confidence": "low",
 "estimate_evidence": "(packed kit id, &HashString[]) -> bool: 143e49430 finds the kit record (stride 0xb8) and copies its +0x48 hash list into the script array; the one caller (case hair) loops the result. Noun guessed."
}
```
