---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _CLEAR_SAVED_PERSCHAR_STATE_FOR_PED

```c
// 0xEB0E902B3EDC3D5C
void _CLEAR_SAVED_PERSCHAR_STATE_FOR_PED(Ped p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC88E0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_CLEAR_SAVED_PERSCHAR_STATE_FOR_PED",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped): component +0x58 -> perschar id, validated, then binary search of the persistent-character table 1478aba10 and zero 0x8B0..0x8E1 of its record; shared.cs calls it before resetting alertness and hogtie flags"
}
```
