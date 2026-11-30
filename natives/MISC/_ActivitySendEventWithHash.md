---
ns: MISC
aliases: ["_ADD_AUDIO_EVENT_WITH_INT"]
confidence: rage.tools estimate low
---
## _ACTIVITY_SEND_EVENT_WITH_HASH

```c
// 0xED6B56790E9B61F3
void _ACTIVITY_SEND_EVENT_WITH_HASH(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04BF0820",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_ACTIVITY_SEND_EVENT_WITH_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_142f71e10(hash1, hash2, &value, FUN_142f72aa0): FUN_142f72aa0 is the HashString value maker 0xF03D uses for boxed hashes; scripts send (owner, 0x4837850A, field) when a stored hash changes, next to 0xBC14 on the same owner"
}
```
