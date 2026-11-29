---
ns: HUD
confidence: rage.tools estimate low
---
## _GET_STORED_MESSAGES

```c
// 0x6F0BCBDE39C5E783
Any _GET_STORED_MESSAGES(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044BF670",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "HUD::_GET_STORED_MESSAGES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: FUN_142f6fb40(DAT_149e24dc8, from, to, type): walks the same 100-entry ring and returns a script array of entry objects (FUN_140aeb590; FUN_1414a2400 copies each 16-byte entry), type 0 takes all; gamemodes reads them newest first into a log list (types 2/3/4 boxed by 0x14EE); sorts after the count getter"
}
```
