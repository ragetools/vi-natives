---
ns: HUD
aliases: ["QUERY_HANDLE_TYPE"]
confidence: rage.tools estimate low
---
## _PLAY_HUD_MESSAGE_06

```c
// 0x8087DCA1216118D5
Hash _PLAY_HUD_MESSAGE_06(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044C1A30",
 "calls": 2,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_PLAY_HUD_MESSAGE_06",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_1444f25f0: 0x70-byte message (FUN_1423c02c0), +0x48 = 6, posted as type 6 via FUN_14225c3b0, returns request id; scriptbase fills style 0xD280BCEC, a float and two handles"
}
```
