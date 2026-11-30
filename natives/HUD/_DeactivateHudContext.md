---
ns: HUD
aliases: ["_BEGIN_UI_STATE"]
confidence: rage.tools estimate low
---
## _DEACTIVATE_HUD_CONTEXT

```c
// 0xB34477990F300C57
void _DEACTIVATE_HUD_CONTEXT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BBF90",
 "calls": 13,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_DEACTIVATE_HUD_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "queues command 0xD802307A with the hash on the same HUD manager queue as 0x21A8 (0x5D615E8F); scripts apply it to f_0 then 21A8 to f_4 of each entry, i.e. leave one state and enter another; noun guessed"
}
```
