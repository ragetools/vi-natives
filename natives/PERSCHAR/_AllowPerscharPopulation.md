---
ns: PERSCHAR
confidence: rage.tools estimate low
---
## _ALLOW_PERSCHAR_POPULATION

```c
// 0x22C463A247D0F0B6
void _ALLOW_PERSCHAR_POPULATION(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC67A0",
 "calls": 217,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PERSCHAR::_ALLOW_PERSCHAR_POPULATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> perschar node FUN_144fcd1c0 -> FUN_1416c3fe0(node,0); +0x1A0 = 1 releases the spawned ped's reference (FUN_141102d60 on +0x1c8) and resets its +0x1fc/+0x204, so 0 keeps it; 0x42C4796C12979D28 and 0x5B6ECB8753541626 are the by-hash set/clear in another bracket; words guessed"
}
```
