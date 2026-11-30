---
ns: UIEVENTS
aliases: ["EVENTS_UI_ON_MESSAGE"]
confidence: rage.tools exe-ghidra-medium
---
## _EVENTS_UI_NOTIFY_OBJECT_CHANGED_BY_HASH

```c
// 0x73E57080F44AEB90
void _EVENTS_UI_NOTIFY_OBJECT_CHANGED_BY_HASH(Hash sourceHash, Any p1);
```

## Parameters
* **sourceHash**:
* **p1**:

## Research
```json
{
 "rva": "0x044CC9F0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "(hash, object) -> 1444d11d0: builds a change message (kind 2) for the object keyed by hash and dispatches via 141290ab0, shared only with _EVENTS_UI_NOTIFY_FIELD_CHANGED(_BY_HASH) and _OBJECT_CHANGED; sits between them as the _BY_HASH variant; script passes (Global, this).",
 "estimate": "UIEVENTS::EVENTS_UI_ON_MESSAGE",
 "estimate_confidence": "low"
}
```
