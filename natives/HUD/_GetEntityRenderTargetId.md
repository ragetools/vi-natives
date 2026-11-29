---
ns: HUD
confidence: rage.tools exe-behaviour-medium
---
## _GET_ENTITY_RENDER_TARGET_ID

```c
// 0x05DB53CE80F94EE6
int _GET_ENTITY_RENDER_TARGET_ID(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C1AB20",
 "calls": 7,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, index) -> int: entity resolved by 140350170, thunk_FUN_1415b9640(entity, index); every call is SET_TEXT_RENDER_ID(this(e, 0x0966(e, 0))) so it returns a render id of the entity render target slot; first handler of the unanchored 0x3c1ab20 run (which reads GET_ < HAS_ < IS_ < REGISTER_ < SET_ < UNREGISTER_)"
}
```
