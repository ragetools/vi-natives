---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_NEWS_ITEM_INFO

```c
// 0xDE4A3C656620D1D1
Any _GET_NEWS_ITEM_INFO(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03CD2600",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_NEWS_ITEM_INFO",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, &found) -> record ptr: 142f74f00 probes the SwissTable of DAT_1492dfbe8 (0x310 groups, 0x30 entries), sets found, else default DAT_1492dff38; scripts copy var[5] and feed field [1] to 0xA685; dfbe8 items are handed out every 36-84 game hours by 0xB4AE; the noun NEWS is a guess that only fits the bracket (after _GET_MONTH_FROM_SECONDS, before GET_NEXT_)"
}
```
