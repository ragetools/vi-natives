---
ns: MISC
aliases: ["_0xB349B42239365CDF"]
confidence: rage.tools estimate low
---
## _DELETE_AMBIENT_CONTEXT

```c
// 0xB349B42239365CDF
void _DELETE_AMBIENT_CONTEXT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C06EF0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "MISC::_DELETE_AMBIENT_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "looks the id up in hash map 147661208 (0x88-byte entries, murmur-mixed key) and tears the entry down (14260f1a0/141b4bd90); script calls it on a stored id when != -1 then sets it to -1; the object kind is unknown"
}
```
