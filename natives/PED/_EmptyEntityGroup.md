---
ns: PED
aliases: ["_FORCE_ENTITY_SPEECH_ENABLED"]
confidence: rage.tools estimate low
---
## _EMPTY_ENTITY_GROUP

```c
// 0xBB80969118514B90
void _EMPTY_ENTITY_GROUP(Entity p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BF2B10",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_EMPTY_ENTITY_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "Resets section 0 of the 0x9E92 object, then walks its member list (+0x20, 0x18 stride), releases each ped's component state with the bool and posts a removal event; called with 1 before 0xEB94 deletes it."
}
```
