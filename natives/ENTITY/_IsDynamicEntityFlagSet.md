---
ns: ENTITY
aliases: ["_IS_ANY_SPEECH_QUEUED_FOR_ENTITY"]
confidence: rage.tools estimate low
---
## _IS_DYNAMIC_ENTITY_FLAG_SET

```c
// 0x473BB18D1D7C82E9
BOOL _IS_DYNAMIC_ENTITY_FLAG_SET(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x03C0D710",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 1,
 "estimate": "ENTITY::_IS_DYNAMIC_ENTITY_FLAG_SET",
 "estimate_confidence": "low",
 "estimate_evidence": "(dynamic entity) -> 1411ac480 component, then its +0x20 object byte +0x413 bit 0x20. Called on the prop _TAG_GET_PROP(0x9A0FE0E5) inside a tagged vehicle, beside IS_PED_RUNNING_MOBILE_PHONE_TASK. Subsystem unconfirmed."
}
```
