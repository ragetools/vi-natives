---
ns: PERSCHAR
aliases: ["_OVERRIDE_PERSCHAR_SCHEDULE"]
confidence: rage.tools estimate low
---
## _OVERRIDE_PERSCHAR_AMBIENT_CONTROL

```c
// 0x89D1EBF498A64119
void _OVERRIDE_PERSCHAR_AMBIENT_CONTROL(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BD2B40",
 "calls": 28,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_OVERRIDE_PERSCHAR_AMBIENT_CONTROL",
 "estimate_confidence": "low",
 "estimate_evidence": "Perschar handle (SharedBy60 resolver) -> sets bit 1 of +0x1a4 on its node and recursively on children (+0x130/+0x138), resetting the spawned ped's +0x1fc/+0x204. Scripts call it right after _FORCE_SPAWN_PERSCHAR / _CREATE_PERSISTENT_CHARACTER."
}
```
