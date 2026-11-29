---
ns: SCRIPT
aliases: ["VI_GET_SCRIPT_ARRAY_BY_NAME"]
confidence: rage.tools exe-behaviour-medium
---
## _TAG_GET_LIST_HASHES

```c
// 0x131BB29DFA1DB33C
Any _TAG_GET_LIST_HASHES(unsigned int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04466B20",
 "calls": 4906,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "1417b8ea0: record = 1417b9080(list hash) -> 1417b90d0 builds a managed int array copy of the members (add-ref 145171ef0); unscoped twin of 0xE9E2F6F6EAE70607; result stored in script fields",
 "scripthook_vi_guess": "VI_GET_SCRIPT_ARRAY_BY_NAME",
 "scripthook_vi_confidence": "verified-descriptive"
}
```
