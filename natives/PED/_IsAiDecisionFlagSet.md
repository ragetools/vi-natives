---
ns: PED
confidence: rage.tools exe-behaviour-medium
---
## _IS_AI_DECISION_FLAG_SET

```c
// 0xA5A0127C4208D043
BOOL _IS_AI_DECISION_FLAG_SET(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BCF2B0",
 "calls": 32,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "ped (CPed 0x94821659) + int bit: FUN_144be84e0 builds a 128-bit mask with bit N and tests it with thunk_FUN_144fdf390 against the decision-maker bitset at FUN_144fdf400+0xc28; literals 2, 37, 39, 90; called next to SET_BLOCKING_OF_NON_TEMPORARY_EVENTS and SET_PED_FLEE_ATTRIBUTES"
}
```
