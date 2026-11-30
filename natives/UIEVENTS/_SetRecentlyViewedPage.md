---
ns: UIEVENTS
aliases: ["_SET_REGION_INACTIVE"]
confidence: rage.tools estimate low
---
## _SET_RECENTLY_VIEWED_PAGE

```c
// 0x1911CB718B03970E
void _SET_RECENTLY_VIEWED_PAGE(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x03E91490",
 "calls": 11,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "UIEVENTS::_SET_RECENTLY_VIEWED_PAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "142b1ac10 removes the id from the stack at 0x1498f8058 (count 0x1498f8054) of the manager at 0x1498f8030, popping it when on top; gamemodes passes an id read from a list entry. Noun unknown; only the stack-remove shape is clear."
}
```
