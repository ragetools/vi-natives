---
ns: OBJECT
aliases: ["_RESET_OBJECT_PHYSICS_STATE"]
confidence: rage.tools estimate low
---
## _BEGIN_OBJECT_REPOSITION

```c
// 0xD648B8B1C7FFB862
void _BEGIN_OBJECT_REPOSITION(Object p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04C18080",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "OBJECT::_BEGIN_OBJECT_REPOSITION",
 "estimate_confidence": "low",
 "estimate_evidence": "Object physics component (144e98ba0 +0xb0) 1438d7cd0(x,0) rewrites its state byte (sets bit 4 when bit 0 set, clears bit 2) and clears bit 28 of an object flag; billionairefun calls it on tagged props before re-placing them"
}
```
