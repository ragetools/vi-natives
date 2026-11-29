---
ns: SCRIPT
aliases: ["VI_GET_SCRIPT_PROP_BY_NAME"]
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_PROP

```c
// 0x50B831D1E99F53A5
Entity _TAG_GET_PROP(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044676D0",
 "calls": 7680,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "141b21cc0 -> 141b21e60 -> 141fbce60: MOV R9D,0x8da61c38 (= joaat('prop')); JMP 140c14570, which returns the table +0x13070 entity only when the record type matches; callers FREEZE_ENTITY_POSITION, SET_ENTITY_VISIBLE",
 "scripthook_vi_guess": "VI_GET_SCRIPT_PROP_BY_NAME",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
