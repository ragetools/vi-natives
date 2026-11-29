---
ns: PLAYER
confidence: rage.tools estimate low
---
## _SET_PERSCHAR_METER_VALUE

```c
// 0x33D253FD995F1CE2
void _SET_PERSCHAR_METER_VALUE(unsigned int p0, int p1);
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
 "estimate": "PLAYER::_SET_PERSCHAR_METER_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (characterHash,int) -> thunk_FUN_142851e60: \"Jason\" -> player manager +0x180, \"Lucia\" -> +0x184, value clamped to [0, FUN_142851ee0()] (stat-derived maximum, only in mode 2); one script fills both to 0xCE7040474F13BC24()"
}
```
