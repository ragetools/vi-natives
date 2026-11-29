---
ns: PED
confidence: rage.tools estimate low
---
## _HAS_AI_GROUP_SECTION_COMPLETED

```c
// 0x5CA5CEF4405ADB37
BOOL _HAS_AI_GROUP_SECTION_COMPLETED(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x04BF5210",
 "calls": 378,
 "arg_cells": 3,
 "return_cells": 1,
 "estimate": "PED::_HAS_AI_GROUP_SECTION_COMPLETED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (groupHandle, section<4) -> bool: 144c079f0 returns section byte +0x27c (cleared by BD6E); same object as 9E92 (resolver 141a0d960); noun unsettled (see 9E92)"
}
```
