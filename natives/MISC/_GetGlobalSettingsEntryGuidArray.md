---
ns: MISC
aliases: ["GET_FORMATION_POSITION_FOR_LEADER"]
confidence: rage.tools estimate low
---
## _GET_GLOBAL_SETTINGS_ENTRY_GUID_ARRAY

```c
// 0x2785B3FB4295D0FA
Entity _GET_GLOBAL_SETTINGS_ENTRY_GUID_ARRAY(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x044FF2B0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 2,
 "estimate": "MISC::_GET_GLOBAL_SETTINGS_ENTRY_GUID_ARRAY",
 "estimate_confidence": "low",
 "estimate_evidence": "twin of 0x2BFC on table +0x140 of the +0x180 store, element stride 0x10; script copies it into a System.Guid list"
}
```
