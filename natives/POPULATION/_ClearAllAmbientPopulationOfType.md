---
ns: POPULATION
aliases: ["_CLEAR_AMBIENT_POPULATION_TYPE"]
confidence: rage.tools estimate low
---
## _CLEAR_ALL_AMBIENT_POPULATION_OF_TYPE

```c
// 0x7AF79158288C46A1
void _CLEAR_ALL_AMBIENT_POPULATION_OF_TYPE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044FCF70",
 "calls": 85,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "POPULATION::_CLEAR_ALL_AMBIENT_POPULATION_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "(type<4): sets one of four global request bytes 0x149E2566C..F, zeroed at the end of the population update; scripts call (0) beside _ENABLE_AMBIENT_POPULATION_TYPE-estimated 0xBEF1(0,0) and a helicopter/plane list; one-shot clear assumed"
}
```
