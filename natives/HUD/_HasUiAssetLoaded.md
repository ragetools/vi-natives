---
ns: HUD
confidence: rage.tools estimate low
---
## _HAS_UI_ASSET_LOADED

```c
// 0xCBEFB608075B7A5B
BOOL _HAS_UI_ASSET_LOADED(Any p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x044BFB60",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "estimate": "HUD::_HAS_UI_ASSET_LOADED",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: thunk FUN_1444f1730(object): FUN_1444f19a0 looks the object up in the UI registry DAT_149e24bc8/bd0 and yields a streaming index (default 0x80000000), FUN_144e3ee00 returns its loaded state from table 0x1498cc2c8; one call site tests it on a script object field; sorts after HAS_STREAMED_TXD_LOADED and before IS_BLIP_ATTACHED_TO_ANY_ENTITY"
}
```
