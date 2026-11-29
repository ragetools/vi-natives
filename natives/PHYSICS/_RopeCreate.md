---
ns: PHYSICS
confidence: rage.tools exe-behaviour-medium
---
## _ROPE_CREATE

```c
// 0x30732038B243CD3B
Entity _ROPE_CREATE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04461590",
 "calls": 9,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "(&rope desc) -> handle: 1444801f0 builds from a large script struct (length f_78 0.25, flags f_D4..f_E0, attach blocks f_C/f_24/f_80); every later rope native is called on the returned value (kidnap p0->f_430, 0x4761 local_1->f_10)"
}
```
