---
ns: MISC
confidence: rage.tools exe-behaviour-medium
---
## _STRING_TO_TEXT_LABEL

```c
// 0x05F33D59170214EA
void _STRING_TO_TEXT_LABEL(Any* p0, Any* p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03E926B0",
 "calls": 6,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(string, dest*, size): the handler jumps to 143e94f90: length of the managed string (145f407f0), copies min(len, size-1) bytes (145f40560) and NUL-terminates; native.cs helpers call it with sizes 8/32/48/64 into fixed locals (TEXT_LABEL_7..63) and return them"
}
```
