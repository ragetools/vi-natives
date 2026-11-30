---
ns: TXD
aliases: ["_REQUEST_TYPED_ASSETS_ASYNC"]
confidence: rage.tools exe-ghidra-adjudicated
---
## _REQUEST_TEXTURE_DICTS_ASYNC

```c
// 0xBD5AB7AE2F0DABE6
Any _REQUEST_TEXTURE_DICTS_ASYNC(Any txdHashes, Any token, int resultType);
```

## Parameters
* **txdHashes**:
* **token**:
* **resultType**:

## Return value

## Research
```json
{
 "rva": "0x044C24E0",
 "calls": 8,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Checks each key of the array with a typed lookup, then starts an async request and returns a task; all 8 callers pass a TxdHashString[], a token and a TypeHandle and await it | adjudicated (B)"
}
```
