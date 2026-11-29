---
ns: CAMERA
confidence: rage.tools estimate low
---
## IS_IN_FULL_FIRST_PERSON_MODE

```c
// 0x6BA55EF6A2A154F5
BOOL IS_IN_FULL_FIRST_PERSON_MODE();
```

## Return value

## Research
```json
{
 "rva": "0x03CD4350",
 "calls": 10,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "CAMERA::IS_IN_FULL_FIRST_PERSON_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: gameplay director (FUN_145047900 -> 0x145073c40) +0x98 == 2 or byte +0xd4; scripts skip camera and postfx work when it is set (with IS_CINEMATIC_CAM_RENDERING); RDR2 0-arg BOOL name inside IS_GAMEPLAY_HINT_ACTIVE..IS_INTERPOLATING_FROM; that +0x98 == 2 is first person is not shown (IS_IN_CINEMATIC_MODE fits as well)"
}
```
