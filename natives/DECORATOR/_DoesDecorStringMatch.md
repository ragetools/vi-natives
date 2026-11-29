---
ns: DECORATOR
aliases: ["DECOR_SET_TIME"]
confidence: rage.tools exe-behaviour-medium
---
## _DOES_DECOR_STRING_MATCH

```c
// 0xD7B73299BFA908E6
BOOL _DOES_DECOR_STRING_MATCH(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03CDA7D0",
 "calls": 10,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "(entity, decor hash, hash) -> bool: FUN_143cda840 reads the type-4 (string) decorator through FUN_14267ea20 and returns value == arg; scripts test 0xD1A4510E against hashes; last handler of the block, after 0x3F73, so a DO name",
 "scripthook_vi_guess": "DECOR_SET_TIME",
 "scripthook_vi_confidence": "inferred-medium"
}
```
