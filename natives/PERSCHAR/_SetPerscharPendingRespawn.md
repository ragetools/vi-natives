---
ns: PERSCHAR
aliases: ["_SET_PERSCHAR_PERSIST"]
confidence: rage.tools estimate low
---
## _SET_PERSCHAR_PENDING_RESPAWN

```c
// 0xA21A9B863500F9D0
void _SET_PERSCHAR_PENDING_RESPAWN(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BDAEE0",
 "calls": 25,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PERSCHAR::_SET_PERSCHAR_PENDING_RESPAWN",
 "estimate_confidence": "low",
 "estimate_evidence": "Perschar sub-object +0x12 = 1 unconditionally, then +0x13 and an escalating cooldown timer (count +0x18, now + hours*3600). Scripts call it after _DISABLE_PERSISTENT_CHARACTER and after 0x98EC."
}
```
