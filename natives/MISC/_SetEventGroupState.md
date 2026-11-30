---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_EVENT_GROUP_STATE

```c
// 0xAD448C4FA59E71C8
void _SET_EVENT_GROUP_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03C14FE0",
 "calls": 3,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_EVENT_GROUP_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "Looks up a group record by hash and writes int +0xc. shared.cs resets the group with C393(-1) then sets the state when nonzero. Noun is a guess."
}
```
