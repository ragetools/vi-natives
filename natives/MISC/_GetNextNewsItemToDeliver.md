---
ns: MISC
confidence: rage.tools estimate low
---
## _GET_NEXT_NEWS_ITEM_TO_DELIVER

```c
// 0xB4AE3238384F9D22
int _GET_NEXT_NEWS_ITEM_TO_DELIVER(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03CD26C0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "MISC::_GET_NEXT_NEWS_ITEM_TO_DELIVER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (array 2 cells) -> hash: 142f74ff0 walks DAT_1492dfbe8 entries skipping the hashes already in the script array; shared.cs calls it when _0xC214 (clock moment passed) fires, hands the hash to the 0xDE4A owner type, then re-arms the moment 36..84 h later; sibling of 0xA536 over the other table"
}
```
