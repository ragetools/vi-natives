---
ns: SCRIPT
aliases: ["VI_GET_SCRIPT_ENTITY_BY_NAME"]
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_PED

```c
// 0x35AC71F2B30D834B
Entity _TAG_GET_PED(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04467430",
 "calls": 123458,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "140aedbf0 -> 140aede00: (tag, current script) -> runtime id (table +0x13058) -> 140c14430 table +0x13060 record type 0x34d90761 = joaat('ped') -> 140c14570, or 0x041f8f66 = joaat('PERSCHAR') -> 142a06470; returns the 2-cell ped; 123k calls feeding SET_PED_CONFIG_FLAG, IS_ENTITY_DEAD",
 "scripthook_vi_guess": "VI_GET_SCRIPT_ENTITY_BY_NAME",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
