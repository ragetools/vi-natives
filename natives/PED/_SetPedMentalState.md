---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_MENTAL_STATE

```c
// 0xD4284D0DB6C62766
void _SET_PED_MENTAL_STATE(Entity p0, int p1);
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
 "estimate_evidence": "confidence:low: (ped, state 0..6): FUN_144be0510 creates component 0x15 unless state is 6 and writes the state at +0x20 -> +0xb4 when not below the minimum +0xb0; 54D7 resets to 6; noun guessed, nothing new"
}
```
