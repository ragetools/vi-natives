---
ns: DATABINDING
aliases: ["DATABINDING_WRITE_INT"]
confidence: rage.tools estimate low
---
## _DATABINDING_TRACK_OBJECT_FIELD

```c
// 0x471E04DBEAF88D46
void _DATABINDING_TRACK_OBJECT_FIELD(int p0, Any* p1, Any p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x044CD080",
 "calls": 3918,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "DATABINDING::_DATABINDING_TRACK_OBJECT_FIELD",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, object-or-type, &field) -> 14133bc10 on databinding manager 149e24db0 (shared with _DATABINDING_IS_SOURCE_REGISTERED): finds the owning object of the field and calls vtable +8 then +0x10(hash, value type, offset); 3918 sites in generated Method_5 field visitors."
}
```
