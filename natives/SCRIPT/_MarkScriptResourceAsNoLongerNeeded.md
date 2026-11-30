---
ns: SCRIPT
aliases: ["_MARK_UI_ASSET_AS_NO_LONGER_NEEDED"]
confidence: rage.tools estimate low
---
## _MARK_SCRIPT_RESOURCE_AS_NO_LONGER_NEEDED

```c
// 0x22A0B8AD97FCFB23
void _MARK_SCRIPT_RESOURCE_AS_NO_LONGER_NEEDED(Any p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044C1270",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_MARK_SCRIPT_RESOURCE_AS_NO_LONGER_NEEDED",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f2ee0(handle): looks the handle up in the UI map (FUN_1444f2f30), then the script handler vfunc +0xa8 releases script resource type 7; scripts call it from an object's cleanup method"
}
```
