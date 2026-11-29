---
ns: PED
aliases: ["_IS_PED_KNOCKED_DOWN"]
confidence: rage.tools exe-behaviour+list-medium
---
## IS_PED_LANDING

```c
// 0x809AA2B646E54C41
BOOL IS_PED_LANDING(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04BD0F20",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "ped -> FUN_145e8f0b0: component 0x25 (FUN_144fa1860) byte +0xe64 bit 7; IS_PED_JUMPING (0x4bd0ea0, the named neighbour) reads the same component (+0xe40 bit 1 / +0xe58 bit 7 via FUN_14501fbb0), so this is a jump-phase flag; scripts test it with GET_PED_CONFIG_FLAG(346) beside IS_PED_RAGDOLL/IS_PED_FALLING; IS_PED_LASSOED is an RDR2 rope state; that bit 7 is landing rather than another jump phase r"
}
```
