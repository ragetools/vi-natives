---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_PROXY_ENABLED

```c
// 0x1447D878C2BBC92C
void _SET_PROXY_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E91230",
 "calls": 12,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_PROXY_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (id, bool): FUN_143e95a80 finds an object by id in table DAT_149dc5d20 (FUN_143909240) and FUN_1439093b0 stores the bool at +0xbd0de, raising or lowering counter 2 (FUN_1433778e0 / FUN_143377970) on change; only introprison; subsystem unknown; between SET_POLICE_IGNORE_PLAYER and SET_RAIN"
}
```
