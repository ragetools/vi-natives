---
ns: COLLECTABLE
confidence: rage.tools exe-behaviour-medium
---
## _COLLECTABLE_GET_DATA_INT

```c
// 0x5701BA0F71F4A5FB
BOOL _COLLECTABLE_GET_DATA_INT(int p0, int p1, Any* p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CCF0A0",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(collectable, key, &out): data value vfunc +0x20 returns a 4-byte integer in EAX; scripts read key 0x1F9F0389 \"TintIndex\" with it, fallback to category twin 0xC6F3CEE762B06AB9 (same +0x20 slot)"
}
```
