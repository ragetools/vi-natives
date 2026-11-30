---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_MENTAL_STATE

```c
// 0xD4284D0DB6C62766
void _SET_PED_MENTAL_STATE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9FB0",
 "calls": 258,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_MENTAL_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "State 0..6: creates component 0x15 unless state is 6 (default), writes +0xb4 when not below the minimum at +0xb0, then refreshes per-entry flags from a threshold table. Scripts set 6 on allies, 1 beside SET_PED_CAN_BE_INCAPACITATED."
}
```
