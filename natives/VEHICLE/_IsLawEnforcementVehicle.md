---
ns: VEHICLE
confidence: rage.tools exe-behaviour-medium
---
## _IS_LAW_ENFORCEMENT_VEHICLE

```c
// 0x1A222320871FDED3
BOOL _IS_LAW_ENFORCEMENT_VEHICLE(Vehicle p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04A89010",
 "calls": 26,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "CVehicle -> 14506c670: component 144db6340 +0x680 tag set holds joaat(\"police\") 0x79fbb0c5, else archetype tag check 1456aaba0; GTA VI says law; LAW < PED_ARMED"
}
```
