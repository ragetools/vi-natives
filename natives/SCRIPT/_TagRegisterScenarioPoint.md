---
ns: SCRIPT
confidence: rage.tools exe-behaviour
---
## _TAG_REGISTER_SCENARIO_POINT

```c
// 0xBFF72BC0132D011F
BOOL _TAG_REGISTER_SCENARIO_POINT(unsigned int p0, Entity p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04468100",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(tag, scenario point) -> bool: 144470a50 -> 142a0ec40 checks record type 0x14984EE1 (joaat \"scenariopoint\") and writes the scenario point table +0x130a0/+0x130a8; scripts pass _TAG_GET_SCENARIO_POINT(x) after DOES_SCENARIO_POINT_EXIST; between shipped _TAG_REGISTER_PROP and _TAG_REGISTER_VEHICLE"
}
```
