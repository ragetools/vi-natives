---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REQUEST_INTERACTION_GROUP_SETTING

```c
// 0xF0A78BF97A818BD1
void _REQUEST_INTERACTION_GROUP_SETTING(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04505870",
 "calls": 59,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_REQUEST_INTERACTION_GROUP_SETTING",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction group, hash): FUN_144513110 -> FUN_1436d8d20 validates the hash in sorted table DAT_148efdb28 and queues {group, hash, 1} on library queue +0x72A0; literals 0xB205F094 x28, 0xE84184D0 x18 unresolved; group-level counterpart of _REQUEST_INTERACTION_PRIORITY (child, queue +0x6E00) just after it; word guessed"
}
```
