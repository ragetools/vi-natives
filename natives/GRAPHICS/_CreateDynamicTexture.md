---
ns: GRAPHICS
confidence: rage.tools estimate low
---
## _CREATE_DYNAMIC_TEXTURE

```c
// 0x1C97BB4B57671734
int _CREATE_DYNAMIC_TEXTURE(int p0, int p1, int p2, BOOL p3);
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
 "rva": "0x03C052D0",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "estimate": "GRAPHICS::_CREATE_DYNAMIC_TEXTURE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (width 512, height 512, format 28, bool) -> int handle: 142615f50 builds a resource descriptor (class 0x326ee401) and allocates it; shared releases it with 0xB349B42239365CDF and uses it with 0x8322B5196D98C143; 28 = R8G8B8A8_UNORM; sorts after 1790, before 320C"
}
```
