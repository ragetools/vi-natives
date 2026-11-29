---
ns: PED
confidence: rage.tools estimate medium
---
## _SET_REMOVE_PED_NETWORKED

```c
// 0x0AA5AD4EC65D03A5
void _SET_REMOVE_PED_NETWORKED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BDB460",
 "calls": 231,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_REMOVE_PED_NETWORKED",
 "estimate_confidence": "medium",
 "estimate_evidence": "order-audit: local: odd one out among SET_PLAYER_FACIAL_MOOD < SET_PLAYER_GREET_DISABLED_FOR_PED < SET_RAGDOLL_BLOCKING_FLAGS < SET_RELATIONSHIP_BETWEEN_GROUPS < SET_REMOVE_PED_NETWORKED < SET_RELATIONSHIP_GROUP_AFFECTS_WANTED_LEVEL < SET_SCENARIO_PED_DENSITY_MULTIPLIER_THIS_FRAME < SET_STAMINA_DEPLETION_MULTIPLIER < SET_STAMINA_RECHARGE_MULTIPLIER; "
}
```
