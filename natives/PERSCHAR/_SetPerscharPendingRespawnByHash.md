---
ns: PERSCHAR
aliases: ["_SET_PERSCHAR_PED_NO_LONGER_NEEDED"]
confidence: rage.tools estimate low
---
## _SET_PERSCHAR_PENDING_RESPAWN_BY_HASH

```c
// 0x4B39FA852F2923A8
void _SET_PERSCHAR_PENDING_RESPAWN_BY_HASH(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDAE90",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PERSCHAR::_SET_PERSCHAR_PENDING_RESPAWN_BY_HASH",
 "estimate_confidence": "low",
 "estimate_evidence": "Hash-keyed twin of 0xA21A: perschar record by hash, sub-object +0x12 = 1 unconditionally and +0x13 with the escalating cooldown timer (now + hours*3600)."
}
```
