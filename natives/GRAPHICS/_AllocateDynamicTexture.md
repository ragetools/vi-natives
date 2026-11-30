---
ns: GRAPHICS
aliases: ["_CREATE_DYNAMIC_TEXTURE"]
confidence: rage.tools estimate low
---
## _ALLOCATE_DYNAMIC_TEXTURE

```c
// 0x1C97BB4B57671734
int _ALLOCATE_DYNAMIC_TEXTURE(int p0, int p1, int p2, BOOL p3);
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
 "estimate": "GRAPHICS::_ALLOCATE_DYNAMIC_TEXTURE",
 "estimate_confidence": "low",
 "estimate_evidence": "(width, height, format, bool) -> index: fills a texture resource descriptor (class 0x326ee401, w/h/format) into a 400-slot pool and returns its slot or -1. Scripts call it with 512, 512, 28."
}
```
