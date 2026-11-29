---
ns: PED
aliases: ["_REMOVE_PED_EMOTIONAL_PRESET"]
confidence: rage.tools exe-behaviour-medium
---
## _REMOVE_EMOTIONAL_PRESET_FROM_PED

```c
// 0xFE57DAA503C454E7
void _REMOVE_EMOTIONAL_PRESET_FROM_PED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD3D80",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, hash) -> 144be5b40: resolves the preset hash with 144be5450 (1419e6220 -> 140a01db0 id, no ped check) and releases it with 144be59e0 (finds (id, ped) in 147612d48 and queues command 0x25 through 140a54d90 vfunc +0xA8), the inverse of _REQUEST_PED_EMOTIONAL_PRESET (144be5450 with ped check -> request 144be5050); RDR2 REMOVE_PED_EMOTIONAL_PRESET fits but sorts outside RELEASE_PERSCHAR_OWNERSHI"
}
```
