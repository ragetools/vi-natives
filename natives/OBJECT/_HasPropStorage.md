---
ns: OBJECT
confidence: rage.tools estimate low
---
## _HAS_PROP_STORAGE

```c
// 0x99AA091336E23A77
BOOL _HAS_PROP_STORAGE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C13FB0",
 "calls": 24,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "OBJECT::_HAS_PROP_STORAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "Entity -> per-type component lookup (140d23460) != 0; scripts call it on tagged props/vehicles before 0x4CE7 (array of the component's entities) and 0xFEF0 (component occupied)."
}
```
