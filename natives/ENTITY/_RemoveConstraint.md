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
 "estimate_evidence": "confidence:low: (id) -> 144fe1540(DAT_14a95dee0 + 0x20ba0, id): handle >= 0x10000 with generation check, deletes the record; ids come from 0xFE05D47DDFE3E5D4(entity, struct{entity, two Vector3 offsets, -1, -1, floats}) at 3c06880 (before CREATE_MARKER); scripts remove it on cleanup next to CLEAR_PED_TASKS_IMMEDIATELY; noun guessed"
}
```
