---
ns: PED
confidence: rage.tools estimate low
---
## _SET_PED_JOB_STATE

```c
// 0xA65A49DF750B91AE
void _SET_PED_JOB_STATE(Entity p0, int p1);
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
 "estimate_evidence": "confidence:low: (ped,hash): FUN_144be0dc0 -> event-response component FUN_144f013e0 +0x2e8 = hash (0 replaced by the default FUN_144fc2180(0,\"\")); cashier missions pass 0 and 0x3CA9FB81 / 0xB53AC261 around STOP_PED_SPEAKING and config flags; bracket SET_PED_IS_IGNORED_BY_AUTO_OPEN_DOORS < x < SET_PED_KEEP_TASK (after 0xF06F); the earlier model word"
}
```
