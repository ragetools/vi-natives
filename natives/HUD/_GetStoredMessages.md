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
 "estimate_evidence": "FUN_1444f4ee0(from, to, type): walks the same 100-entry ring (+0xd0, head +0x714, count +0x718) and returns a script array of 16-byte entries, filtered by type (or 5) when type != 0; gamemodes calls it after 0xF568 counts."
}
```
