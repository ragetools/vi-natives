---
ns: SCRIPT
aliases: ["_GET_ITEM_SELECTOR_SINGLETON"]
confidence: rage.tools estimate low
---
## _NEW_SCRIPT_OBJECT

```c
// 0xB89BC0616F45DACC
Any _NEW_SCRIPT_OBJECT();
```

## Return value

## Research
```json
{
 "rva": "0x044CC260",
 "calls": 11,
 "arg_cells": 0,
 "return_cells": 1,
 "estimate": "SCRIPT::_NEW_SCRIPT_OBJECT",
 "estimate_confidence": "low",
 "estimate_evidence": "() -> object: 145bdcbc0 ensures script class 0xDA7C2A51027CAE27 is registered (145bdcdb0 builds its member table) and returns the refcounted instance at 149e24bf0; scripts store it, call .Initialize() then Method_3(p2). Noun kept from earlier estimate."
}
```
