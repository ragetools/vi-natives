---
ns: MISC
confidence: rage.tools exe-behaviour
---
## _QUATERNION_CONJUGATE

```c
// 0xD428C97CC219B340
Vector3 _QUATERNION_CONJUGATE(Vector3 p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04D02530",
 "calls": 13,
 "arg_cells": 2,
 "return_cells": 2,
 "evidence": "144d03640: xor sign of all lanes then blendps mask 8 restores w: (-x,-y,-z,w); script: _QUATERNION_MULTIPLY(_QUATERNION_CONJUGATE(a), b)"
}
```
