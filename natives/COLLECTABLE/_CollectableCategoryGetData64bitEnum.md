---
ns: COLLECTABLE
confidence: rage.tools estimate low
---
## _COLLECTABLE_CATEGORY_GET_DATA_64BIT_ENUM

```c
// 0x2775E4827D907A69
BOOL _COLLECTABLE_CATEGORY_GET_DATA_64BIT_ENUM(int p0, int p1, int p2, Any* p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03CCE790",
 "calls": 1,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "COLLECTABLE::_COLLECTABLE_CATEGORY_GET_DATA_64BIT_ENUM",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (cat, sub, attribute, &out) -> found: thunk 143cea290 finds the attribute, *out = its 64-bit +0x10; shared.cs wraps it after item twin 0xBB71, rejects 0xF2D9B733D92CEB44 and checks System.Enum.IsDefined; must sort before GET_DATA_ARRAY_SIZE and GET_DATA_BOOL, hence the digit-led word"
}
```
