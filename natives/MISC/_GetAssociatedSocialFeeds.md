---
ns: MISC
aliases: ["_GET_SOCIAL_FEED_LIST"]
confidence: rage.tools estimate low
---
## _GET_ASSOCIATED_SOCIAL_FEEDS

```c
// 0xB7C49838D170D6A7
Entity _GET_ASSOCIATED_SOCIAL_FEEDS(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD2DF0",
 "calls": 6,
 "arg_cells": 1,
 "return_cells": 2,
 "estimate": "MISC::_GET_ASSOCIATED_SOCIAL_FEEDS",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash) -> span {ptr, count, stride 8} from the index DAT_1492dfb90+0x68; gamemodes iterates it and resolves each element with 0xCF39 (feed record). Must sort before GET_FINAL_RENDERED_CAM_COORD."
}
```
