---
ns: ENTITY
confidence: rage.tools estimate low
---
## _REMOVE_CONSTRAINT

```c
// 0x35CE4BC91654C7BA
void _REMOVE_CONSTRAINT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C10BB0",
 "calls": 4,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "ENTITY::_REMOVE_CONSTRAINT",
 "estimate_confidence": "low",
 "estimate_evidence": "(id >= 0x10000, generation in high 16 bits) looks up a record in pool 0x14a95dee0+0x20ba0 under lock and deletes it; ids come from 0xFE05D47D (entity, entity, two offsets); scripts call it when releasing a held boat/heli/vehicle."
}
```
