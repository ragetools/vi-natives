---
ns: TASK
aliases: ["_RESET_AMBIENT_IN_SPHERE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _RESET_SCENARIO_POINTS_IN_SPHERE

```c
// 0x6BD9D020BE9E9B7C
void _RESET_SCENARIO_POINTS_IN_SPHERE(Vector3 coords, float radius);
```

## Parameters
* **coords**:
* **radius**:

## Research
```json
{
 "rva": "0x04461340",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "Bounds-checks the coords, builds a sphere shape, runs the CLEAR_AREA helper on it, then 1433f4640 (clears bit 4 at +0x70 and frees the slot of each listed scenario point inside) and 14201e770; scripts call it after disabling a scenario group. | third blind reading agrees: _RESET_SCENARIO_POINTS_IN_AREA"
}
```
