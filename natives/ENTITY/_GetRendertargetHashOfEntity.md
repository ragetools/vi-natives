---
ns: ENTITY
confidence: rage.tools exe-behaviour-medium
---
## _GET_RENDERTARGET_HASH_OF_ENTITY

```c
// 0x0966BC4A9F574FC6
int _GET_RENDERTARGET_HASH_OF_ENTITY(Entity p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Return value

## Research
```json
{
 "rva": "0x03C0C270",
 "calls": 4,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "(entity, slot 0..3) -> int: archetype (+0x20) model key +0x60 looked up by 14260ddb0 in table DAT_1476611a8/b0 (0xF0-byte entries, 4 x 0x38 slots, value +0x20); scripts pass it with the entity to 0x05DB53CE and then SET_TEXT_RENDER_ID; family with 0xC65C/0x667E/0xBB2B"
}
```
