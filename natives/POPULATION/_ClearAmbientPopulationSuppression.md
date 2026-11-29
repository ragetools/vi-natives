---
ns: POPULATION
confidence: rage.tools estimate low
---
## _CLEAR_AMBIENT_POPULATION_SUPPRESSION

```c
// 0x1AA6FC204BED798C
void _CLEAR_AMBIENT_POPULATION_SUPPRESSION();
```

## Research
```json
{
 "rva": "0x044FD000",
 "calls": 2,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "POPULATION::_CLEAR_AMBIENT_POPULATION_SUPPRESSION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (): FUN_143b43ac0(DAT_149e256f0) drains a lock-free queue (0x14926a708/718); scripts call it on a character-switch path and when flag 0x100000 is set; meaning from the earlier estimate only"
}
```
