---
ns: PERSCHAR
aliases: ["_SET_PERSCHAR_KEEP_ACTIVE"]
confidence: rage.tools estimate low
---
## _SET_PERSCHAR_DISMISSED

```c
// 0x98EC55ADF4C56654
void _SET_PERSCHAR_DISMISSED(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDAD90",
 "calls": 22,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_SET_PERSCHAR_DISMISSED",
 "estimate_confidence": "low",
 "estimate_evidence": "Perschar sub-object: sets +0x12 only if the info flag +0x113 allows it, then +0x13 with an escalating cooldown (count +0x18, now + hours*3600 at +0x14). Called before 0xA21A and _FORCE_DESPAWN_PERSCHAR."
}
```
