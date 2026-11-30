---
ns: PERSCHAR
aliases: ["_SET_PERSCHAR_METER_VALUE"]
confidence: rage.tools estimate low
---
## _SET_PERSCHAR_RELATIONSHIP_LEVEL

```c
// 0x33D253FD995F1CE2
void _SET_PERSCHAR_RELATIONSHIP_LEVEL(Hash p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04507090",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_SET_PERSCHAR_RELATIONSHIP_LEVEL",
 "estimate_confidence": "low",
 "estimate_evidence": "(characterHash,int) -> thunk_FUN_142851e60: Jason -> player manager +0x180, Lucia -> +0x184, value clamped to [0, stat-derived maximum]; meter noun guessed"
}
```
