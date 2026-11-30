---
ns: TASK
confidence: rage.tools exe-ghidra-consensus
---
## _SET_SCENARIO_POINT_RADIUS

```c
// 0xA8D808BA0CA20D9C
void _SET_SCENARIO_POINT_RADIUS(Entity scenarioPoint, float radius);
```

## Parameters
* **scenarioPoint**:
* **radius**:

## Research
```json
{
 "rva": "0x04462930",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Scenario point lookup then 1433e6310(point, float), the same helper CREATE_SCENARIO_POINT_HASH uses for its -1.0 argument; bankheistsetup passes -1.0 on found points; RADIUS unverified | blind second reading: _SET_SCENARIO_POINT_RADIUS"
}
```
