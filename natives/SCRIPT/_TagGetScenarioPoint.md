---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_SCENARIO_POINT

```c
// 0x0C201D841C5F1050
Entity _TAG_GET_SCENARIO_POINT(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044677F0",
 "calls": 2580,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "141cf5520 -> 141cf56c0 (tag -> id via +0x13058) -> 141fbc6c0 table +0x130a0 (0x14 stride) 16-byte handle; results go to _SET_SCENARIO_POINT_FLAG, _GET_SCENARIO_POINT_COORDS/_HEADING, _GET_PED_USING_SCENARIO_POINT, DOES_SCENARIO_POINT_EXIST; list type 0x14984ee1 = joaat('scenariopoint')"
}
```
