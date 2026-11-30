---
ns: SCRIPT
aliases: ["_GET_WATCHED_SCRIPT_ITEMS"]
confidence: rage.tools estimate low
---
## _GET_EVENT_TYPES_AT_INDEX

```c
// 0x5C5835CC943D0D9B
BOOL _GET_EVENT_TYPES_AT_INDEX(int p0, Any p1, Entity p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x029CC290",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "SCRIPT::_GET_EVENT_TYPES_AT_INDEX",
 "estimate_confidence": "low",
 "estimate_evidence": "(type, &index, int[] out) -> more: copies keys of the items 0x4566 cached (thread +0x54c count, +0x550 list) into the array, advances index; shared.cs loops while it returns true"
}
```
