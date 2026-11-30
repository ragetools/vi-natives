---
ns: HUD
aliases: ["_CLEAR_DISPLAYED_MESSAGES_OF_TYPE"]
confidence: rage.tools estimate low
---
## _STOP_ACTIVE_MESSAGES_OF_TYPE

```c
// 0xD462AAF772414BFB
void _STOP_ACTIVE_MESSAGES_OF_TYPE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BD000",
 "calls": 41,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_STOP_ACTIVE_MESSAGES_OF_TYPE",
 "estimate_confidence": "low",
 "estimate_evidence": "queues command 3 with the type into the UI message manager queue +0x1418 (manager shared with SET_BLIP_PRIORITY and _REGISTER_UI_MESSAGE_CALLBACK); scripts pass small types (1, 4) after clearing the cached objective"
}
```
