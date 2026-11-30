---
ns: PLAYER
aliases: ["_APPLY_RELATIONSHIP_CHANGE"]
confidence: rage.tools estimate low
---
## _ADD_RELATIONSHIP_MODIFIER

```c
// 0x47843B2F01E68D8C
void _ADD_RELATIONSHIP_MODIFIER(Hash p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044FC120",
 "calls": 180,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_ADD_RELATIONSHIP_MODIFIER",
 "estimate_confidence": "low",
 "estimate_evidence": "Player manager 0x14a94b7a8 (unless disabled at +400/+0x191): special hashes 0x97452F44/0x39465B8F, else looks the hash up in the relationship config map (+0x140, 0x150-byte slots) and applies its deltas; scripts pass (event hash, script hash)."
}
```
