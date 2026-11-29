---
ns: HUD
confidence: rage.tools exe-behaviour+list-signature-differs
---
## TEXT_BLOCK_REQUEST

```c
// 0x0AEFBBF666EBA88C
BOOL TEXT_BLOCK_REQUEST(int p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044CB470",
 "calls": 227,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "(hash) -> bool; builds a request object for the hash and calls the text manager FUN_140a54d90 vtable+0x98, the manager TEXT_BLOCK_DELETE calls at +0xA8 with type 0x30; literal 0x8321A1B0 resolves to text block ie_pracq; RDR name, untaken, sorts after TEXT_BLOCK_IS_LOADED (handler 0x44cb350) and before TRIGGER_SONAR_BLIP"
}
```
