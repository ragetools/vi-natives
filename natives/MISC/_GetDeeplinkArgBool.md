---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_DEEPLINK_ARG_BOOL

```c
// 0x9887ABBBBA8F8913
BOOL _GET_DEEPLINK_ARG_BOOL(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD1340",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_DEEPLINK_ARG_BOOL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (key, &out) -> found: manager DAT_147bb4f18 (FUN_14154c9a0, the one 0x5A92 sends \"mode=Story000\"), lookup FUN_141dfa490 then 142930330 parses the text against \"true\"/\"yes\"/\"1\"/\"false\"/\"no\"; scripts try 0x2CA5 (present), 0x3821, 0x9887, 0xE565, 0xFF0A on each key; DEEPLINK is a guess, BOOL is shown"
}
```
