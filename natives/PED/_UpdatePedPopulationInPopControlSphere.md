---
ns: PED
confidence: rage.tools exe-ghidra-consensus-3
---
## _UPDATE_PED_POPULATION_IN_POP_CONTROL_SPHERE

```c
// 0xE651EE13D1357758
void _UPDATE_PED_POPULATION_IN_POP_CONTROL_SPHERE(BOOL toggle);
```

## Parameters
* **toggle**:

## Research
```json
{
 "rva": "0x04BDCC30",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "FUN_144bdd900 stores the bool in a global byte that the pop control sphere clear also resets. The one call sets 1 right after _SET_POP_CONTROL_SPHERE. | third blind reading agrees: _UPDATE_PED_POPULATION_USING_CONTROL_SPHERE"
}
```
