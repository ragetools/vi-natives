---
ns: MISC
aliases: ["_CLAIM_COMPOUND"]
confidence: rage.tools estimate low
---
## _ADJUST_COMPOUND_SNAPSHOT_FLAGS

```c
// 0x1790CCB4DF2EC0CF
void _ADJUST_COMPOUND_SNAPSHOT_FLAGS(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C05280",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_ADJUST_COMPOUND_SNAPSHOT_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "(compound, owner, flags): stores owner at +0x28 and flags at +0x2c of the compound record (142afa5f0) when they change and posts a compound event. Scripts call it after _CREATE_SNAPSHOT_OF_COMPOUND and OR new bits into the flags they read back."
}
```
