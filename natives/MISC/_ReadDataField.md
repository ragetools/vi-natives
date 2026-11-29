---
ns: MISC
confidence: rage.tools estimate low
---
## _READ_DATA_FIELD

```c
// 0x9ED8C3C3883D9C74
void _READ_DATA_FIELD(Any* p0, Any p1, int p2, Entity p3, Any p4, Any* p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x03CD5650",
 "calls": 52,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "MISC::_READ_DATA_FIELD",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (script object, key, index, System.Type, unused, int, &out): FUN_143cdba50 finds a field descriptor by (type, key) (FUN_143cdba00) and copies element [index] of its size into out; only caller program is headerdata, which unpacks the result into bytes and shorts; must sort before REGISTER_HATED_TARGETS_AROUND_PED"
}
```
