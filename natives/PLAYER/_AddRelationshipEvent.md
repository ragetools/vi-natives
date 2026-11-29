---
ns: PLAYER
confidence: rage.tools exe-behaviour-medium
---
## _ADD_RELATIONSHIP_EVENT

```c
// 0x7242767019B55A14
void _ADD_RELATIONSHIP_EVENT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FC0D0",
 "calls": 79,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "thunk_FUN_142852070(hash): looks the hash up in the relationship config at player manager DAT_14a94b7a8+0x140 (+0x78/+0x80 event map, entry value +4), returns if stat \"Relationship\"(0xAB1347A3).Disable(0x21C828AF).<hash> is set, else adds the value to the points total +0x17C clamped by level thresholds read through 0x3BD8's getter (key 0xF1ACEF1C) and the partner mode +0x194==2; scripts pass one e"
}
```
