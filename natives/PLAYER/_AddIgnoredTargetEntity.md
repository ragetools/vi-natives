---
ns: PLAYER
aliases: ["_ADD_NON_TARGETABLE_ENTITY"]
confidence: rage.tools estimate low
---
## _ADD_IGNORED_TARGET_ENTITY

```c
// 0x664F7B66A047DC8C
void _ADD_IGNORED_TARGET_ENTITY(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03C04A10",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_ADD_IGNORED_TARGET_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "Appends the entity pool id to a capped unique list (count 14a49c294) that the targeting code tests (1455c2e50) and uses to clear a target entry. airportheistdrone calls it after forcing gameplay cam heading limits."
}
```
