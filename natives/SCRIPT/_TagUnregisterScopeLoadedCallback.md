---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_UNREGISTER_SCOPE_LOADED_CALLBACK

```c
// 0x52BD1C5D435AEB45
void _TAG_UNREGISTER_SCOPE_LOADED_CALLBACK();
```

## Research
```json
{
 "rva": "0x04468680",
 "calls": 22,
 "arg_cells": 0,
 "return_cells": 0,
 "evidence": "141b57930: per-script record (1417f8520) +0x20 handle released by 14139b230; +0x20 is the delegate set by 0x272F4B91CAB1B055 (141b76450 checks +0x20), whose callback runs once per scope and sets the script's ready flag; always called with its twin 2C29 in cleanup"
}
```
