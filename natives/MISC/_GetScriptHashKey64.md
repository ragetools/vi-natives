---
ns: MISC
aliases: ["GET_SCRIPT_STACK_SIZE"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_SCRIPT_HASH_KEY_64

```c
// 0xD37EFD1FF61FC00A
Any _GET_SCRIPT_HASH_KEY_64(const char* string);
```

## Parameters
* **string**:

## Return value

## Research
```json
{
 "rva": "0x03E879B0",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Hashes the string with hash function slot 0xC of the engine hash table (same hasher GET_HASH_KEY reaches) and returns the full 64-bit cell; native.cs wraps it as a typed-hash constructor (0 for empty). Which hash namespace slot 0xC is, unknown. | third blind reading agrees: _GET_SCRIPT_HASH_KEY"
}
```
