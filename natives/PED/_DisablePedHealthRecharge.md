---
ns: PED
aliases: ["DISABLE_PED_HEATSCALE_OVERRIDE"]
confidence: rage.tools exe-behaviour-medium
---
## _DISABLE_PED_HEALTH_RECHARGE

```c
// 0xD23837F020F51507
void _DISABLE_PED_HEALTH_RECHARGE(Entity p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC95F0",
 "calls": 14,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "component 0x15 (FUN_145049640, created on demand) +0x17 bit1 cleared, FUN_142b83ac0(ped,0) -> FUN_14151a710 sets +0x89 of the health object to 0; scripts call it right after SET_ENTITY_HEALTH lowers health or _SET_PED_HEALTH_CONFIG; recharge is inferred",
 "scripthook_vi_guess": "DISABLE_PED_HEATSCALE_OVERRIDE",
 "scripthook_vi_confidence": "inferred-medium"
}
```
