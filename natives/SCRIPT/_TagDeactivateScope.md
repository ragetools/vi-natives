---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_DEACTIVATE_SCOPE

```c
// 0x30A139CBBDC97C89
void _TAG_DEACTIVATE_SCOPE(int p0, BOOL p1, BOOL p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04466210",
 "calls": 777,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "144477ef0 -> 142a1be80(mgr, scope, b, b): finds the scope in the script's active list (rec+0x10, count +0xc), memmoves it out and appends it to the pending list (+0x20, count +0x1c) that 0xD061D7EC020433E7 later drains; scripts call (scope, 0, 0) in cleanup functions"
}
```
