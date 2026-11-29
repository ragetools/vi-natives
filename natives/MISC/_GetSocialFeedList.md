---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_SOCIAL_FEED_LIST

```c
// 0xB7C49838D170D6A7
Entity _GET_SOCIAL_FEED_LIST(int p0);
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
 "estimate": "MISC::_GET_SOCIAL_FEED_LIST",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash) -> 2-cell array {ptr, count, stride 8}: 142f74cc0 binary-searches the third index DAT_1492dfb90 +0x68; gamemodes reads each element and resolves it with 0xCF39 (the dfb90 group record), so a list of groups; run after GET_POSIX_TIME"
}
```
