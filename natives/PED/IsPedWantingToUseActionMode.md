---
ns: PED
aliases: ["_IS_PED_USING_ACTION_MODE_2"]
confidence: rage.tools exe-behaviour+list-medium
---
## IS_PED_WANTING_TO_USE_ACTION_MODE

```c
// 0x518ED3FC144DF729
BOOL IS_PED_WANTING_TO_USE_ACTION_MODE(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD1DB0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> FUN_144be6db0: MOV DL,1; JMP 0x140394fb0, the action-mode core that IS_PED_USING_ACTION_MODE (0x4bd1c70) also reaches via 0x140394fa0 (MOV DL,1) and that reads the move-blend component FUN_144d9f7c0; same subsystem as the GTA V command (WantsToUseActionMode); IS_PED_WEARING_HELMET reads no helmet; medium because the GTA V name is dev-only and the two handlers are now identical"
}
```
