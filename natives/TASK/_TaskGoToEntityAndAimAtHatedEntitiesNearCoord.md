---
ns: TASK
confidence: rage.tools exe-behaviour
---
## _TASK_GO_TO_ENTITY_AND_AIM_AT_HATED_ENTITIES_NEAR_COORD

```c
// 0x2532048ECA2A8720
void _TASK_GO_TO_ENTITY_AND_AIM_AT_HATED_ENTITIES_NEAR_COORD(Entity p0, Entity p1, Vector3 p2, float p3, float p4, int p5, int p6, unsigned int p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x044C6160",
 "calls": 4,
 "arg_cells": 11,
 "return_cells": 0,
 "evidence": "proved: the handler starts script task 0x58, and the GTA VI parser schema ScriptTaskTypes 0x58 is 0x5D5637FC = case-kept joaat of SCRIPT_TASK_GO_TO_ENTITY_AND_AIM_AT_HATED_ENTITIES_NEAR_COORD. (ped, entity, vector, float, float, int, int, firing pattern) = 11 cells, script task 0x58: GO_TO_COORD_AND_AIM_AT_HATED_ENTITIES_NEAR_COORD is 0x50, ANY_MEANS 0x51, EXTRA_PARAMS 0x52, GO_TO_ENTITY 0x57, so 0x58 is the next GO_TO_ENTITY_* name; scripts pass the target entity, its coords, 2.0, 25.0, 2, 4 and 0xD6FF6D61, the same shape as the 11-cell COORD variant; sorts before TASK_GO_TO_ENTITY_WHI"
}
```
