---
ns: SCRIPT
aliases: ["VI_GET_SCRIPT_PERSCHAR_BY_NAME"]
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_PERSCHAR_PED

```c
// 0x3A50DE2EA1CAA9DD
Entity _TAG_GET_PERSCHAR_PED(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044674F0",
 "calls": 22675,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "144473220 -> 142a0a5b0 -> 142a06470: same PERSCHAR slot as 0x29BD103B42C45009 but +0x28 (the PERSCHAR branch of GET_PED); result goes to SET_PED_CONFIG_FLAG, _IS_PED_IN_ANY_CONVERSATION, GET_ENTITY_COORDS; INDEX < PED keeps the pair in address order",
 "scripthook_vi_guess": "VI_GET_SCRIPT_PERSCHAR_BY_NAME",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
