---
ns: DATABINDING
confidence: rage.tools exe-behaviour-medium
---
## _DATABINDING_IS_SOURCE_REGISTERED

```c
// 0x0621945AFE1CE937
BOOL _DATABINDING_IS_SOURCE_REGISTERED(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CC510",
 "calls": 196,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash) -> bool: registry DAT_149e24db0 vtable+0x18 lookup != 0, the registry 0xA6F162820AC173A1 binds objects into; scriptbase main() guards each singleton with if (!this(hash)) { new type; Method_1(obj) }"
}
```
