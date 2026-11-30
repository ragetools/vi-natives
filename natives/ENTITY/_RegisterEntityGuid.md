---
ns: ENTITY
aliases: ["REGISTER_SCRIPT_EVENT_HANDLER"]
confidence: rage.tools estimate low
---
## _REGISTER_ENTITY_GUID

```c
// 0x3FB8B0D662E10230
void _REGISTER_ENTITY_GUID(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C10410",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "ENTITY::_REGISTER_ENTITY_GUID",
 "estimate_confidence": "low",
 "estimate_evidence": "Inserts the 64-bit argument into a hashed set at 0x147663bf8 under its lock; one script calls it with a run of 64-bit hash constants during setup; owning subsystem unknown, noun a guess."
}
```
