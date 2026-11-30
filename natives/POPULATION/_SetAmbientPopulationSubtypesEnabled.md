---
ns: POPULATION
aliases: ["_SET_AMBIENT_POPULATION_SUBTYPE_SUPPRESSED"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_AMBIENT_POPULATION_SUBTYPES_ENABLED

```c
// 0xC1414CDE12049AED
void _SET_AMBIENT_POPULATION_SUBTYPES_ENABLED(BOOL toggle, int mask);
```

## Parameters
* **toggle**:
* **mask**:

## Research
```json
{
 "rva": "0x044FDA00",
 "calls": 39,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(bool, mask 1/2/4): writes the bool to globals 0x146D31B60/61/62 per bit, next to the type flags 0xBEF1 writes; heist scripts disable/enable all three with 0xBEF1(x,3) and 0x7AF7(3) | blind second reading: _SET_AMBIENT_POPULATION_CATEGORY_ENABLED"
}
```
