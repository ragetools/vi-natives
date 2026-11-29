---
ns: PLAYER
confidence: rage.tools estimate low
---
## _GET_MUTUAL_RELATIONSHIP_BONUS

```c
// 0xCE7040474F13BC24
int _GET_MUTUAL_RELATIONSHIP_BONUS();
```

## Return value

## Research
```json
{
 "rva": "0x045006F0",
 "calls": 3,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "PLAYER::_GET_MUTUAL_RELATIONSHIP_BONUS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> int: thunk_FUN_142851ee0 returns 0 unless player manager DAT_14a94b7a8 +0x194 (relationship mode) == 2, then stat(0x7D37A82D)*0.01*(stat(0xF1ACEF1C level threshold)-stat(0x7B63028A)) from the Relationship stat group (FUN_142851ce0); a script passes it for both jason 0x257E5BAC and lucia 0x2FE5AF54 to 0x33D253FD995F1CE2, story000 returns early when it is <= 0"
}
```
