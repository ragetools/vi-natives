---
ns: ANIMSCRIPT
confidence: rage.tools exe-behaviour
---
## _ANIMSCRIPT_IS_PED_IN_ANY_VEHICLE

```c
// 0xBD108B2F2E5D5F55
BOOL _ANIMSCRIPT_IS_PED_IN_ANY_VEHICLE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x031828E0",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Ped slot 0x47 component: (+0x898 != 0) && (+0x10 bit 5); exactly the test 0x144dd7510 that the engine's IS_PED_IN_ANY_VEHICLE path (0x140b43640) uses for the ped's vehicle; script suppresses an outdoor/rain effect when true"
}
```
