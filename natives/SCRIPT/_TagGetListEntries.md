---
ns: SCRIPT
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_LIST_ENTRIES

```c
// 0x38FC5EA0A8D3624D
Entity _TAG_GET_LIST_ENTRIES(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04466AC0",
 "calls": 100,
 "arg_cells": 1,
 "return_cells": 2,
 "evidence": "1444758d0: record = 1417b9080(list hash); returns 16 bytes {ptr record+0x10, count record+0xc, stride 4}, a view over the member tag hashes; scripts iterate it with native.func_00FC6E/func_00FC62 and resolve each with 0x2C024B662D58A645"
}
```
