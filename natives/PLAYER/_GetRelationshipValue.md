---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _GET_RELATIONSHIP_VALUE

```c
// 0x90E741FD01D39097
float _GET_RELATIONSHIP_VALUE();
```

## Return value

## Research
```json
{
 "rva": "0x045018B0",
 "calls": 7,
 "arg_cells": 0,
 "return_cells": 1,
 "evidence": "returns float from relationship manager DAT_14a94b7a8 +0x17c; story000 compares it with _GET_RELATIONSHIP_STAT_INT thresholds and picks \"loss\" when it drops",
 "estimate": "PLAYER::_GET_RELATIONSHIP_VALUE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: () -> float: FUN_145f18490 = (float) player manager DAT_14a94b7a8 +0x17c (the manager whose +0x194 mode and Relationship stats the neighbours read); a script checks it lies in a struct [f_8, f_C] range; sorts after _GET_RELATIONSHIP_STAT_INT"
}
```
