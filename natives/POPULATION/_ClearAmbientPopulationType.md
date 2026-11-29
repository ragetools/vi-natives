---
ns: POPULATION
confidence: rage.tools estimate low
---
## _CLEAR_AMBIENT_POPULATION_TYPE

```c
// 0x7AF79158288C46A1
void _CLEAR_AMBIENT_POPULATION_TYPE(int p0);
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
 "estimate": "POPULATION::_CLEAR_AMBIENT_POPULATION_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: type < 4: sets one of four global bytes 0x149E2566C..F (table PTR 0x146625DC0); the same bytes are zeroed at the end of the population update FUN_142E421C0 and by 0xBEF170AE2373F20A(enable=1,type); scripts call it with 0..3 beside 0xBEF1 and DISABLE_AMBIENT_ROAD_POPULATION; meaning of the flag unknown"
}
```
