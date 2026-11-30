---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_JOB_STATE

```c
// 0xA65A49DF750B91AE
void _SET_PED_JOB_STATE(Ped p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD9460",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_JOB_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(ped,hash): FUN_144be0dc0 stores the hash at +0x2e8 of the event-response component FUN_144f013e0 (0 replaced by the hash of an empty string); cashier missions pass 0, 0x3CA9FB81 and 0xB53AC261 beside _SET_DECISION_MAKER_OVERRIDE. Noun guessed."
}
```
