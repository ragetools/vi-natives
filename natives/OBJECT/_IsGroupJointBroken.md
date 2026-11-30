---
ns: OBJECT
aliases: ["_IS_GROUP_OF_ENTITY_BROKEN"]
confidence: rage.tools estimate low
---
## _IS_GROUP_JOINT_BROKEN

```c
// 0x6289CDECA0F87635
BOOL _IS_GROUP_JOINT_BROKEN(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04502C70",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "OBJECT::_IS_GROUP_JOINT_BROKEN",
 "estimate_confidence": "low",
 "estimate_evidence": "resolves entity, validates bone via the _LATCH_OBJECT_JOINT helper, reads the fragment group record (FUN_144e25680) flag byte; scripts skip driving the joint (0xE0D1) when it is true; exact flag guessed"
}
```
